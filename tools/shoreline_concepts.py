"""Concept-only vector masks and review sheets. Never writes shell/phone CAD.

Uses the unchanged shell-study-v2 mesh and synthetic demo screenshots from the
app checkout. PDF/SVG coordinates are millimetres, screen origin at centre,
x right, y down, notch left. No claim of measured notch/sensor keep-outs.
"""
import argparse, hashlib, json, math, sys
from pathlib import Path

p = argparse.ArgumentParser()
p.add_argument('--deps', required=True)
p.add_argument('--screens', required=True)
p.add_argument('--render', action='store_true')
a = p.parse_args()
sys.path.insert(0, a.deps)
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT.parents[1] / 'output/crescent-mockup-v1/.deps'))
import numpy as np
from shapely.geometry import Polygon, box, LineString
from PIL import Image, ImageOps, ImageDraw, ImageFont
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.lib.pagesizes import A4

OUT = ROOT / 'docs/hardware/river-stone/iphone-mount/shoreline-concepts-v5'
OUT.mkdir(exist_ok=True)
TMP = ROOT / 'local/shoreline-concepts-v5'
TMP.mkdir(parents=True, exist_ok=True)
SCREEN = Path(a.screens)
W, H, PPM = 1792*25.4/326, 828*25.4/326, 326/50.8
INK, PAPER = '#263735', '#f3f0e9'

names = {'B':'Drift pool - flowing top and bottom'}
descriptions = {'B':'Shallow flowing edges recover screen height. Both end profiles retained.'}
source_contract=OUT.parent/'shoreline-concepts-v1/boundary-contract.json'
original_b=json.loads(source_contract.read_text(encoding='utf-8'))['concepts']['B']
source_curves={'B':np.array(original_b['cubic_beziers_mm'],float)}

def max_x(cs):
    values=[]
    for q in cs:
        p0,p1,p2,p3=q[:,0]
        aa=-p0+3*p1-3*p2+p3;bb=3*p0-6*p1+3*p2;cc=-3*p0+3*p1
        ts=[0.,1.]+[float(t.real) for t in np.roots([3*aa,2*bb,cc])
                    if abs(t.imag)<1e-10 and 0<t.real<1]
        values.extend(aa*t**3+bb*t**2+cc*t+p0 for t in ts)
    return max(values)

def sample(cs):
    t=np.linspace(0,1,101)[:-1,None]
    return np.concatenate([(1-t)**3*q[0]+3*(1-t)**2*t*q[1]+3*(1-t)*t*t*q[2]+t**3*q[3] for q in cs])

def svg_path(cs):
    f=lambda pt: ','.join(f'{v:.4f}' for v in pt)
    return 'M '+f(cs[0][0])+' '+' '.join('C '+' '.join(f(v) for v in q[1:]) for q in cs)+' Z'

def pdf_path(c,cs):
    path=c.beginPath(); path.moveTo(*cs[0][0])
    for q in cs:path.curveTo(*q[1],*q[2],*q[3])
    path.close();return path

# Use a densely sampled reference with a small numerical containment tolerance.
# No print/CAD geometry is expanded or rewritten.
baseline=box(-69.45+6.5,-31.85+6.5,69.45-6.5,31.85-6.5).buffer(6.5,quad_segs=1000)
model={}
for key, original_cs in source_curves.items():
    # Original B has twelve cubic segments. Segments 2..5 form its right end;
    # 8..11 form its left end. Preserve the entire end profiles rigidly.
    right_shift_mm=69.45-max_x(original_cs[2:6]);delta=np.array([right_shift_mm,0.])
    cs=original_cs.copy()
    cs[2:6]+=delta
    # Lengthen only the adjoining top/bottom spans. Moving the adjacent
    # control handle with its endpoint preserves the shoulder tangents.
    cs[1,2:]+=delta
    cs[6,:2]+=delta
    assert np.array_equal(cs[8:12],original_cs[8:12])
    assert np.allclose(cs[2:6]-delta,original_cs[2:6],atol=1e-12,rtol=0)
    # Raise/lower the two central junctions to the passed height limit.
    # Horizontal inner handles make shallow bows, not straight clipped edges.
    # Keep shoulder endpoints and their tangent handles unchanged.
    centre_x=right_shift_mm/2
    cs[0,2]=[centre_x-20,-31.85];cs[0,3]=[centre_x,-31.85]
    cs[1,0]=cs[0,3];cs[1,1]=[centre_x+20,-31.85]
    cs[6,2]=[centre_x+20,31.85];cs[6,3]=[centre_x,31.85]
    cs[7,0]=cs[6,3];cs[7,1]=[centre_x-20,31.85]
    assert np.array_equal(cs[0,:2],original_cs[0,:2])
    assert np.array_equal(cs[7,2:],original_cs[7,2:])
    assert abs(max_x(cs[2:6])-69.45)<1e-10
    for q,next_q in zip(cs,np.roll(cs,-1,axis=0)):
        assert np.allclose(q[-1],next_q[0])
        incoming=q[3]-q[2]; outgoing=next_q[1]-next_q[0]
        assert np.dot(incoming,outgoing)>0
        assert abs(float(np.linalg.det(np.stack([incoming,outgoing]))))<1e-8
    poly=Polygon(sample(cs))
    assert poly.is_valid and baseline.buffer(.00001).covers(poly), (key,'outside passed aperture')
    # Do not translate the outline to the phone centre or mirror a left crop.
    # Retain original B safe vertical bounds; recover horizontal space independently.
    inset=poly.buffer(-2.0); halfh=(207-original_b['hardware_content_insets_pt']['top'])/PPM; left_limit=-100;right_limit=100
    for y in np.linspace(-halfh,halfh,1101):
        row=inset.intersection(LineString([(-100,y),(100,y)]))
        left_limit=max(left_limit,row.bounds[0]);right_limit=min(right_limit,row.bounds[2])
    insets={'left':math.ceil((W/2+left_limit)*PPM),'right':math.ceil((W/2-right_limit)*PPM),
            'top':math.ceil((H/2-halfh)*PPM-1e-9),'bottom':math.ceil((H/2-halfh)*PPM-1e-9)}
    rounded_rect=box(-W/2+insets['left']/PPM,-H/2+insets['top']/PPM,
                     W/2-insets['right']/PPM,H/2-insets['bottom']/PPM)
    assert inset.covers(rounded_rect), (key,'rounded software inset violates edge margin')
    centroid=[poly.centroid.x,poly.centroid.y]
    bands={}
    for band,y0,y1 in [('upper_cap',-28,-halfh),('upper',-halfh,-17),('middle',-17,17),('lower',17,halfh),('lower_cap',halfh,28)]:
        rows=[inset.intersection(LineString([(-100,y),(100,y)])).bounds
              for y in np.linspace(y0,y1,501)]
        l=math.ceil((W/2+max(r[0] for r in rows))*PPM)
        r=math.ceil((W/2-min(r[2] for r in rows))*PPM)
        assert inset.buffer(.00001).covers(box(-W/2+l/PPM,y0,W/2-r/PPM,y1))
        bands[band]={'y_interval_mm':[y0,y1],'y_interval_full_screen_pt':[(y0+H/2)*PPM,(y1+H/2)*PPM],
                     'left_inset_pt':l,'right_inset_pt':r}
    model[key]={'name':names[key],'cubic_beziers_mm':cs.tolist(),'svg_path_mm':svg_path(cs),
        'bounds_mm':list(poly.bounds),'area_mm2':round(poly.area,2),
        'percent_of_current_aperture_area':round(100*poly.area/baseline.area,1),
        'centroid_mm':[round(v,6) for v in centroid],
        'centroid_full_screen_pt':[round((centroid[0]+W/2)*PPM,2),round((centroid[1]+H/2)*PPM,2)],
        'content_edge_clearance_mm':2,'hardware_content_insets_pt':insets,
        'content_bands':bands,
        'content_rectangle_method':'Broad safe rectangle retained; centre content can extend into upper/lower cap bands; exact contour governs placement',
        'right_boundary':'Original v1 B segments 2..5 translated rigidly until outermost x meets 69.45 mm',
        'right_translation_mm':[right_shift_mm,0.],
        'unchanged_left_segments':[8,9,10,11],
        'translated_right_segments':[2,3,4,5],
        'flowing_top_bottom_segments':[0,1,6,7],
        'top_bottom_extrema_mm':[-31.85,31.85],
        'source_boundary':'shoreline-concepts-v1/boundary-contract.json concepts.B',
        'right_trim_at_mid_height_mm':round(69.45-poly.intersection(LineString([(-100,0),(100,0)])).bounds[2],4),
        'screen_pt':[896,414],'screen_px':[1792,828],
        'minimum_left_trim_mm_over_notch_band_y_plus_minus_18':round(min(x+69.45 for x,y in sample(cs) if x<0 and abs(y)<18),3)}
    (OUT/f'{key.lower()}-boundary.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="150.9mm" height="75.7mm" viewBox="-75.45 -37.85 150.9 75.7"><path d="{svg_path(cs)}" fill="none" stroke="black" stroke-width="0.15"/></svg>',encoding='utf-8')

contract={'status':'CONCEPT ONLY - B is the preferred direction; this refinement is not physically accepted or implemented',
 'basis':'Original B end profiles retained; right end translated; top and bottom gently bowed to passed height limits; zero spacers unchanged',
 'coordinate_system':'Centre of current aperture; x right, y down; notch left; mm',
 'display_mapping':'Nominal centred panel from Apple 1792 x 828 at 326 ppi; not measured registration',
 'display_mm':[W,H],'points_per_mm':PPM,
 'mapping_to_full_screen_points':'u=(x+display_width_mm/2)*points_per_mm; v=(y+display_height_mm/2)*points_per_mm',
 'software_rule':'Content envelope: componentwise max(hardware_content_insets_pt, actual UIKit safeAreaInsets + 8pt). Do not add both. Full-bleed field stays full screen. Preserve actual tap sizes; no implementation until mask selected.',
 'centering':'Do not symmetrise the insets or translate the cutout back to the hidden phone centre. Align UI within the usable visible region; centroid_full_screen_pt is an optical reference, not a command to move every control. Placement within the stone can be judged separately at final CAD stage.',
 'limits':['No exact Apple notch or optical field-of-view drawing obtained','2 mm content clearance is a trial margin, not finger validation','User permits covering front optics; microphone route remains unverified','Paper trials cannot validate a future enclosed acoustic duct'],
 'concepts':model}
(OUT/'boundary-contract.json').write_text(json.dumps(contract,indent=2)+'\n',encoding='utf-8')

# Metric paper templates. The mask is split into a lift-away left shore.
pdf=canvas.Canvas(str(OUT/'paper-mask-trials.pdf'),pagesize=A4)
pdf.setTitle('Still Water shoreline - full-size removable paper masks')
for key in model:
    cs=np.array(model[key]['cubic_beziers_mm'])
    pdf.setFillColor(INK);pdf.setFont('Helvetica-Bold',21);pdf.drawString(18*mm,277*mm,f'{key} / {names[key]}')
    pdf.setFont('Helvetica',10);pdf.drawString(18*mm,269*mm,'1:1 concept trial only. Print Actual size / 100%; disable Fit to page.')
    pdf.drawString(18*mm,262*mm,descriptions[key])
    pdf.saveState();pdf.translate(105*mm,195*mm);pdf.scale(mm,-mm)
    pdf.setFillColorRGB(.91,.9,.87);pdf.setStrokeColorRGB(.15,.2,.19);pdf.setLineWidth(.15)
    pdf.rect(-75.45,-37.85,150.9,75.7,stroke=1,fill=1)
    pdf.setFillColorRGB(1,1,1);pdf.drawPath(pdf_path(pdf,cs),stroke=1,fill=1)
    pdf.setDash(1,.8);pdf.setStrokeColorRGB(.55,.55,.55)
    pdf.roundRect(-69.45,-31.85,138.9,63.7,6.5,stroke=1,fill=0)
    pdf.setStrokeColorRGB(.18,.45,.45);pdf.line(-62,-37.85,-62,37.85)
    pdf.setDash();pdf.setStrokeColorRGB(.15,.2,.19)
    for x,y,dx,dy in [(0,-37.85,0,4),(0,37.85,0,-4),(-75.45,0,4,0),(75.45,0,-4,0)]:pdf.line(x,y,x+dx,y+dy)
    pdf.restoreState()
    pdf.setFont('Helvetica',9)
    lines=[
      'NOTCH / RECEIVER LEFT                                      LIGHTNING / BOTTOM MICROPHONES RIGHT',
      'Cut the outer rectangle and remove the white opening. Keep the coloured ring.',
      'Dashed rounded rectangle = existing 138.9 x 63.7 mm opening: registration only.',
      'Blue dashed cut separates the left shore: attach it with removable tape to the CASE only.',
      'Use the four centre ticks to align the mask to the current opening. Do not align to the stone edge.',
      'Lift the left section away for baseline microphone checks; a paper mask is not a duct test.',
      'Do not seal paper/tape onto the receiver grille or phone glass. No front spacers.',
      'Front optics may be covered by user choice. Voice performance still needs physical validation.',
      '',
      'Try NOW, Library and quiet water at your normal seated viewing angle.',
      'Check all four corners, left notch concealment, readable titles, Back and edge touches.',
      'Top and bottom flow to the height limit; both end profiles remain unchanged.',
      'Stop if the paper catches a gesture or contacts the display. Lift away; do not press it down.',
    ]
    for i,line in enumerate(lines):pdf.drawString(18*mm,(145-i*5.1)*mm,line)
    pdf.setLineWidth(.5);pdf.line(18*mm,57*mm,68*mm,57*mm)
    for x in (18,68):pdf.line(x*mm,55*mm,x*mm,59*mm)
    pdf.drawString(18*mm,50*mm,'This line MUST measure 50 mm before cutting.')
    pdf.setFont('Helvetica',8);pdf.drawString(18*mm,24*mm,'2026-12-06 | Existing printed fit and shell unchanged | No final microphone/channel dimensions approved')
    pdf.showPage()
pdf.save()

if a.render:
    import vtk
    from vtk.util.numpy_support import numpy_to_vtk
    s,c=math.sin(math.radians(50)),math.cos(math.radians(50))
    origin=np.array([0,-55+37.85*c-1.6*s,36+37.85*s+1.6*c])
    def pose(x,y,z=0):return origin+np.array([x,-c*y+s*z,-s*y-c*z])
    shell=vtk.vtkSTLReader();shell.SetFileName(str(OUT.parent/'shell-study-v2/shell.stl'));shell.Update()
    frame_reader=vtk.vtkSTLReader();frame_reader.SetFileName(str(OUT.parent/'sample-v3r1/snug-frame-0p20-r6p5.stl'));frame_reader.Update()
    transform=vtk.vtkTransform();mat=vtk.vtkMatrix4x4()
    matrix=[[-1,0,0,origin[0]],[0,c,s,origin[1]],[0,s,-c,origin[2]],[0,0,0,1]]
    for row in range(4):
        for col in range(4):mat.SetElement(row,col,matrix[row][col])
    transform.SetMatrix(mat);tf=vtk.vtkTransformPolyDataFilter();tf.SetTransform(transform);tf.SetInputConnection(frame_reader.GetOutputPort());tf.Update()
    # Synthetic demo captures only. Full-phone screenshots contain EXIF rotation.
    now=ImageOps.exif_transpose(Image.open(SCREEN/'First-contact-touched.png')).convert('RGB')
    water=ImageOps.exif_transpose(Image.open(SCREEN/'Presence-full-phone-after-6s.png')).convert('RGB')
    assert now.size == water.size == (1792,828)
    library=Image.open(SCREEN/'StillWater-library-1510x692.png').convert('RGB')
    # Match current KioskHost: safe area (44,0,44,21), then Design.fit +8.
    scale=min((896-88-16)/1048,(414-21-16)/480)
    cw,ch=1048*scale,480*scale
    left,top=(896-cw)/2,(414-21-ch)/2
    # A fixture-sized screenshot is a content canvas, not the full LCD.
    # Outer background is a representative extension; it carries no controls.
    libcanvas=library.resize((round(cw*2),round(ch*2)))
    px,py=round(left*2),round(top*2)
    libfull=Image.fromarray(np.pad(np.asarray(libcanvas),
        ((py,828-py-libcanvas.height),(px,1792-px-libcanvas.width),(0,0)),mode='edge'))
    screens={'NOW':now,'Library':libfull,'Quiet water':water}
    for name,im in screens.items():im.save(TMP/(name.replace(' ','-')+'.png'))

    def actor_poly(poly,color,ren):
        normals=vtk.vtkPolyDataNormals();normals.SetInputData(poly);normals.SetFeatureAngle(45);normals.Update()
        mapper=vtk.vtkPolyDataMapper();mapper.SetInputConnection(normals.GetOutputPort())
        actor=vtk.vtkActor();actor.SetMapper(mapper);actor.GetProperty().SetColor(*color);actor.GetProperty().SetInterpolationToPhong();ren.AddActor(actor);return actor

    def ring(cs,ren,color):
        outer=np.array([[-70,-32.4],[70,-32.4],[70,32.4],[-70,32.4]])
        inner=sample(cs)[::-1]
        points=vtk.vtkPoints();lines=vtk.vtkCellArray();idx=0
        for contour in (outer,inner):
            n=len(contour)
            for x,y in contour:points.InsertNextPoint(*pose(x,y,-.035))
            for j in range(n):lines.InsertNextCell(2);lines.InsertCellPoint(idx+j);lines.InsertCellPoint(idx+(j+1)%n)
            idx+=n
        poly=vtk.vtkPolyData();poly.SetPoints(points);poly.SetLines(lines)
        tri=vtk.vtkContourTriangulator();tri.SetInputData(poly);tri.Update()
        actor_poly(tri.GetOutput(),color,ren)

    def display(im,ren):
        # Put a texture on the unchanged nominal glass plane, preserving screen scale.
        plane=vtk.vtkPlaneSource();plane.SetOrigin(*pose(-W/2,H/2,1.2));plane.SetPoint1(*pose(W/2,H/2,1.2));plane.SetPoint2(*pose(-W/2,-H/2,1.2));plane.Update()
        arr=np.array(im)[::-1].copy();data=vtk.vtkImageData();data.SetDimensions(im.width,im.height,1);data.GetPointData().SetScalars(numpy_to_vtk(arr.reshape(-1,3),deep=True))
        tex=vtk.vtkTexture();tex.SetInputData(data);tex.InterpolateOn()
        actor=actor_poly(plane.GetOutput(),(1,1,1),ren);actor.SetTexture(tex);actor.GetProperty().LightingOff()

    def render(key,state,angle=False,frame=False,outline=None):
        ren=vtk.vtkRenderer();ren.SetBackground(.953,.941,.914)
        color=(.91,.91,.88) if frame else (.74,.70,.62)
        actor_poly(tf.GetOutput() if frame else shell.GetOutput(),color,ren)
        display(screens[state],ren);ring(np.array(model[key]['cubic_beziers_mm'] if outline is None else outline),ren,color)
        cam=ren.GetActiveCamera();normal=np.array([0,-s,c]);up=np.array([0,c,s]);focus=origin+up*(0 if frame else 4)
        cam.SetPosition(*(focus+normal*500+(np.array([150,0,50]) if angle else 0)));cam.SetFocalPoint(*focus);cam.SetViewUp(*up);cam.ParallelProjectionOn();cam.SetParallelScale(49 if frame else 84 if angle else 81)
        win=vtk.vtkRenderWindow();win.SetOffScreenRendering(1);win.AddRenderer(ren);win.SetSize(980,540 if frame else 700);win.SetMultiSamples(4);win.Render()
        grab=vtk.vtkWindowToImageFilter();grab.SetInput(win);grab.Update()
        dest=TMP/f'{key}-{state.replace(" ","-")}{"-angle" if angle else ""}{"-frame" if frame else ""}.png'
        writer=vtk.vtkPNGWriter();writer.SetFileName(str(dest));writer.SetInputConnection(grab.GetOutputPort());writer.Write();win.Finalize();return Image.open(dest).convert('RGB')

    titlefont=ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf',38)
    font=ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',25)
    small=ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',21)
    previous=json.loads((OUT.parent/'shoreline-concepts-v4/boundary-contract.json').read_text(encoding='utf-8'))['concepts']['B']
    board=Image.new('RGB',(1960,1920),PAPER);d=ImageDraw.Draw(board)
    d.text((40,20),'B Drift pool / recover height with a natural flow',font=titlefont,fill=INK)
    d.text((40,80),'Shallow top and bottom bows reach the passed height limits. Both end profiles stay unchanged.',font=font,fill=INK)
    for col,label,outline in [(0,'Previous B / unnecessary height crop',previous['cubic_beziers_mm']),
                              (1,'Revised B / flowing top and bottom',None)]:
        d.text((col*980+40,140),label,font=font,fill=INK)
        for row,state in enumerate(screens):
            board.paste(render('B',state,frame=True,outline=outline),(col*980,210+row*540))
            d.text((col*980+40,210+row*540),state,font=font,fill=INK)
    d.text((40,1850),'Concept only. Optics may be covered; microphone path and physical mask fit still require validation.',font=small,fill=INK)
    board.save(OUT/'printed-frame-comparison.png')
    render('B','NOW',True).save(OUT/'flowing-b-on-current-shell.png')
    recovery=Image.new('RGB',(1960,760),PAPER);d=ImageDraw.Draw(recovery)
    d.text((40,20),'B Drift pool / more screen, softly flowing edges',font=titlefont,fill=INK)
    for col,label,outline in [(0,'Previous B / unnecessary height crop',previous['cubic_beziers_mm']),
                              (1,'Revised B / shallow flowing top and bottom',None)]:
        recovery.paste(render('B','Quiet water',frame=True,outline=outline),(980*col,150))
        d.text((980*col+40,102),label,font=font,fill=INK)
    d.text((40,710),'End profiles unchanged. Top and bottom reach the available height naturally, without straight cuts.',font=small,fill=INK)
    recovery.save(OUT/'flowing-height-comparison.png')

# Evidence that concept generation did not rewrite released/proposed CAD.
cad_paths=list((OUT.parent/'shell-study-v2').glob('*.stl'))+list((OUT.parent/'sample-v3r1').glob('*.stl'))
audit={'date':'2026-12-06','status':'Concept geometry checks only',
       'baseline_aperture_area_mm2':baseline.area,
       'all_contours_simple_and_inside_passed_opening':True,
       'sampled_points_per_contour':len(cs)*100,
       'containment_numerical_tolerance_mm':0.00001,
       'all_curve_joins_tangent_continuous':True,
       'left_end_matches_original_B_exactly':True,
       'right_end_matches_original_B_after_translation':True,
       'right_translation_mm':right_shift_mm,
       'analytic_rightmost_x_mm':max_x(cs[2:6]),
       'top_bottom_extrema_mm':[-31.85,31.85],
       'top_bottom_control_points_inside_height_limits':bool(np.all(np.abs(cs[[0,1,6,7],:,1])<=31.85)),
       'nominal_screen_mm':[W,H],
       'cad_sha256':{str(f.relative_to(ROOT)).replace('\\','/'):hashlib.sha256(f.read_bytes()).hexdigest() for f in cad_paths},
       'render_basis':'Unchanged shell-study-v2/shell.stl; planar paper mask overlay, no final CAD',
       'not_validated':['Exact notch silhouette','Acoustics','Finger access','User preference']}
(OUT/'checks.json').write_text(json.dumps(audit,indent=2)+'\n',encoding='utf-8')
print(json.dumps({k:{'area_percent':v['percent_of_current_aperture_area'],'insets_pt':v['hardware_content_insets_pt'],'left_trim_mm':v['minimum_left_trim_mm_over_notch_band_y_plus_minus_18']} for k,v in model.items()},indent=2))
print(OUT)
