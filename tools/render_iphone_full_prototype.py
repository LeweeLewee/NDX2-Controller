"""Actual mesh assembly and print support-access views for the full prototype."""
from pathlib import Path
import argparse,sys,math,json
p=argparse.ArgumentParser();p.add_argument('--deps',required=True);p.add_argument('--revision',choices=['v1','v2','v3'],default='v1');p.add_argument('--orientation',choices=['front-down','base-down'],default='front-down');a=p.parse_args();sys.path.insert(0,a.deps)
import vtk,numpy as np
from PIL import Image,ImageDraw,ImageFont
ROOT=Path(__file__).resolve().parents[1];BASE=ROOT/'docs/hardware/river-stone/iphone-mount'
OUT=BASE/('full-prototype-'+a.revision);SOURCE=BASE/({'v1':'shell-study-v3','v2':'shell-study-v4','v3':'shell-study-v5'}[a.revision])
def stl(path):
    r=vtk.vtkSTLReader();r.SetFileName(str(path));r.Update();return r.GetOutput()
def actor(poly,color,offset=(0,0,0),opacity=1):
    normals=vtk.vtkPolyDataNormals();normals.SetInputData(poly);normals.SetFeatureAngle(35)
    m=vtk.vtkPolyDataMapper();m.SetInputConnection(normals.GetOutputPort());ac=vtk.vtkActor();ac.SetMapper(m)
    ac.GetProperty().SetColor(*color);ac.GetProperty().SetOpacity(opacity);ac.GetProperty().SetInterpolationToPhong();ac.SetPosition(*offset);return ac
def cube(bounds):
    c=vtk.vtkCubeSource();c.SetBounds(*bounds);c.Update();return c.GetOutput()
def render(actors,camera,focus,scale,path,up=(0,0,1)):
    ren=vtk.vtkRenderer();ren.SetBackground(.953,.941,.914)
    for ac in actors:ren.AddActor(ac)
    cam=ren.GetActiveCamera();cam.SetPosition(*camera);cam.SetFocalPoint(*focus);cam.SetViewUp(*up);cam.ParallelProjectionOn();cam.SetParallelScale(scale)
    win=vtk.vtkRenderWindow();win.SetOffScreenRendering(1);win.SetSize(1000,750);win.AddRenderer(ren);win.Render()
    cap=vtk.vtkWindowToImageFilter();cap.SetInput(win);cap.Update();w=vtk.vtkPNGWriter();w.SetFileName(str(path));w.SetInputConnection(cap.GetOutputPort());w.Write();win.Finalize()
stone=(.82,.79,.71);green=(.20,.43,.36);dark=(.09,.16,.15)
shell=stl(SOURCE/'shell.stl');cover=stl(SOURCE/'cover.stl')
keepers=[stl(SOURCE/(n+'.stl')) for n in ['keeper--35','keeper-0']]
s,c=math.sin(math.radians(50)),math.cos(math.radians(50))
phone=cube((-75.45,75.45,-37.85,37.85,1.2,9.52))
tf=vtk.vtkTransform();tf.Translate(0,-55+37.85*c-1.6*s,36+37.85*s+1.6*c);tf.RotateX(50);tf.RotateY(180)
if a.revision=='v3':tf.SetMatrix(np.array(json.loads((SOURCE/'validation.json').read_text())['phone_pose']).ravel())
pf=vtk.vtkTransformPolyDataFilter();pf.SetTransform(tf);pf.SetInputData(phone);pf.Update()
render([actor(shell,stone),actor(pf.GetOutput(),dark)],(120,-500,215),(0,0,48),93,OUT/'assembly-front.png')
render([actor(shell,stone),*[actor(q,green) for q in keepers],actor(cover,(.6,.62,.57),(0,0,-38))],(180,-260,-400),(0,0,22),125,OUT/'assembly-underside.png')
print_shell=stl(OUT/a.orientation/'plate.stl')
bed=actor(cube((-128,128,-128,128,-3,-.3)),(.68,.70,.68))
render([bed,actor(print_shell,stone)],(240,-380,270),(0,0,45),145,OUT/'print-orientation.png')
plane=vtk.vtkPlane();plane.SetOrigin(0,0,0);plane.SetNormal(1,0,0)
clip=vtk.vtkClipPolyData();clip.SetInputData(print_shell);clip.SetClipFunction(plane);clip.Update()
lines=np.load(ROOT/'local'/('iphone-full-prototype-'+a.revision if a.revision!='v1' else 'iphone-full-prototype')/a.orientation/'support-lines.npz')['lines']
points=vtk.vtkPoints();cells=vtk.vtkCellArray()
for x,y,xx,yy,z in lines:
    i=points.InsertNextPoint(x,y,z);j=points.InsertNextPoint(xx,yy,z);cells.InsertNextCell(2);cells.InsertCellPoint(i);cells.InsertCellPoint(j)
poly=vtk.vtkPolyData();poly.SetPoints(points);poly.SetLines(cells)
mp=vtk.vtkPolyDataMapper();mp.SetInputData(poly);ac=vtk.vtkActor();ac.SetMapper(mp);ac.GetProperty().SetColor(.62,.36,.13)
render([actor(clip.GetOutput(),stone),ac],(-250,-330,260),(0,0,50),125,OUT/'support-cutaway.png')
im=Image.new('RGB',(2000,1690),'#f3f0e9');d=ImageDraw.Draw(im)
font=lambda n:ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',n)
d.text((35,20),'River Stone / full prototype / actual CAD geometry',font=font(36),fill='#263833')
for i,(file,label) in enumerate([('assembly-front.png','Assembled front / phone proxy behind the shoreline'),('assembly-underside.png','Underside cover lowered / rear keeper positions'),('print-orientation.png','Plate 1 / '+a.orientation+' on the P1S bed'),('support-cutaway.png','Cutaway / actual supports shown at selected layers')]):
    x=i%2*1000;y=95+i//2*780;im.paste(Image.open(OUT/file),(x,y));d.rectangle((x,y+690,x+1000,y+750),fill='#f3f0e9');d.text((x+25,y+700),label,font=font(24),fill='#263833')
d.text((35,1650),'Remove supports through the open underside and screen aperture before fitting the phone or bank.',font=font(24),fill='#263833')
im.save(OUT/'prototype-build-guide.png');print(OUT/'prototype-build-guide.png')
