"""Compare actual whole-body geometry with the approved appearance reference."""
from pathlib import Path
import sys,argparse,json
p=argparse.ArgumentParser();p.add_argument('--deps',required=True);p.add_argument('--selected',default='J');p.add_argument('--engineered',action='store_true');a=p.parse_args()
ROOT=Path(__file__).resolve().parents[1];WS=ROOT.parents[1];sys.path.insert(0,a.deps);sys.path.insert(0,str(WS/'output/crescent-mockup-v1/.deps'))
import vtk,numpy as np,trimesh
from vtk.util.numpy_support import numpy_to_vtk,numpy_to_vtkIdTypeArray,vtk_to_numpy
from PIL import Image,ImageDraw,ImageFont
from iphone_pebble_form import phone_pose
BASE=ROOT/'docs/hardware/river-stone/iphone-mount';OUT=BASE/'whole-form-v5'

def render(path,T,camera=(140,-500,215),focus=(0,0,40),scale=99,output=None,up=(0,0,1)):
    m=trimesh.load_mesh(path,process=True)
    points=vtk.vtkPoints();points.SetData(numpy_to_vtk(m.vertices,deep=True));cells=vtk.vtkCellArray()
    cells.ImportLegacyFormat(numpy_to_vtkIdTypeArray(np.c_[np.full(len(m.faces),3),m.faces].astype(np.int64).ravel(),deep=True))
    poly=vtk.vtkPolyData();poly.SetPoints(points);poly.SetPolys(cells)
    normals=vtk.vtkPolyDataNormals();normals.SetInputData(poly);normals.SplittingOff();normals.Update();poly=normals.GetOutput()
    dv=vtk_to_numpy(poly.GetPoints().GetData());df=vtk_to_numpy(poly.GetPolys().GetConnectivityArray()).reshape(-1,3)
    poly.GetPointData().SetNormals(numpy_to_vtk(trimesh.Trimesh(vertices=dv,faces=df,process=False).vertex_normals,deep=True))
    mapper=vtk.vtkPolyDataMapper();mapper.SetInputData(poly);actor=vtk.vtkActor();actor.SetMapper(mapper)
    actor.GetProperty().SetColor(.88,.83,.73);actor.GetProperty().SetInterpolationToPhong();actor.GetProperty().SetAmbient(.3);actor.GetProperty().SetDiffuse(.62);actor.GetProperty().SetSpecular(.04);actor.GetProperty().SetSpecularPower(24)
    ren=vtk.vtkRenderer();ren.SetBackground(.95,.94,.91);ren.AddActor(actor)
    # Rounded glass outline: the old rectangular proxy falsely protruded at corners.
    pts=[]
    for cx,cy,start in [(64.45,26.85,0),(-64.45,26.85,90),(-64.45,-26.85,180),(64.45,-26.85,270)]:
        for th in np.linspace(np.radians(start),np.radians(start+90),40):pts.append([cx+11*np.cos(th),cy+11*np.sin(th),1.2])
    pp=trimesh.transform_points(pts,T);sp=vtk.vtkPoints();sp.SetData(numpy_to_vtk(pp,deep=True));sf=vtk.vtkCellArray();sf.InsertNextCell(len(pp))
    for j in range(len(pp)):sf.InsertCellPoint(j)
    sd=vtk.vtkPolyData();sd.SetPoints(sp);sd.SetPolys(sf);mp=vtk.vtkPolyDataMapper();mp.SetInputData(sd);screen=vtk.vtkActor();screen.SetMapper(mp);screen.GetProperty().SetColor(.055,.13,.11);ren.AddActor(screen)
    for pos,intensity in [((-200,-250,350),.85),((200,-160,150),.4)]:
        light=vtk.vtkLight();light.SetLightTypeToSceneLight();light.SetPosition(*pos);light.SetFocalPoint(0,0,40);light.SetIntensity(intensity);ren.AddLight(light)
    cam=ren.GetActiveCamera();cam.SetPosition(*camera);cam.SetFocalPoint(*focus);cam.SetViewUp(*up);cam.ParallelProjectionOn();cam.SetParallelScale(scale)
    win=vtk.vtkRenderWindow();win.SetOffScreenRendering(1);win.AddRenderer(ren);win.SetSize(1100,700);win.Render()
    cap=vtk.vtkWindowToImageFilter();cap.SetInput(win);cap.Update();w=vtk.vtkPNGWriter();w.SetFileName(str(output));w.SetInputConnection(cap.GetOutputPort());w.Write();win.Finalize()

def main():
    font=lambda n:ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',n)
    im=Image.new('RGB',(2200,1570),'#f2f0e8');d=ImageDraw.Draw(im)
    d.text((35,20),'River Stone / rebuilt whole-body form',font=font(40),fill='#263833')
    d.text((35,78),'Original reference and actual geometry. Oval sections, tapered crown, curved lower body.',font=font(26),fill='#263833')
    ref=Image.open(BASE/'shoreline-concepts-v6/river-stone-appearance-concept.png')
    crop=ref.crop((280,298,1075,715));crop.thumbnail((1040,570));im.paste(crop,(30,180))
    d.text((30,755),'Approved appearance reference / cropped, aspect retained',font=font(26),fill='#263833')
    names=[a.selected]*3 if a.selected else ['D','E','F']
    for i,name in enumerate(names,1):
        params=json.loads((OUT/name/'form-parameters.json').read_text());T=np.array(params['phone_pose'])
        file=BASE/'shell-study-v5/shell.stl' if a.engineered else OUT/name/'form-preview.stl';view={}
        if a.selected and i==2:view=dict(camera=(0,-500,45),focus=(0,0,45),scale=90)
        if a.selected and i==3:view=dict(camera=(350,-450,220),focus=(0,0,40),scale=100)
        dest=OUT/name/('review-'+str(i)+'.png');render(file,T,output=dest,**view)
        x=(i%2)*1100;y=120+(i//2)*710;im.paste(Image.open(dest),(x,y))
        d.rectangle((x,y+620,x+1100,y+700),fill='#f2f0e8')
        label=f"{name} / {params['width']} x {params['depth']} x {params['height']} mm nominal"
        if a.selected:label=['','Actual model / seated view','Actual model / straight-on view','Actual model / three-quarter view'][i]
        d.text((x+25,y+630),label,font=font(27),fill='#263833')
    d.text((35,1515),'Actual exported shell geometry. Fixed v6 aperture and zero-spacer fit; whole-body shape and internal packaging revised.' if a.engineered else 'Form evaluation before engineering release. Fixed aperture size; whole-body dimensions and phone assembly height revised.',font=font(25),fill='#263833')
    dest=OUT/(('engineered-form-review.png' if a.engineered else 'selected-form-review.png') if a.selected else 'whole-form-comparison.png');im.save(dest);print(dest)

if __name__=='__main__':main()
