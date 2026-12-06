"""Render actual exported trial/shell geometry, never an AI appearance proxy."""
from pathlib import Path
import argparse,sys,math
p=argparse.ArgumentParser();p.add_argument('--deps',required=True);a=p.parse_args();sys.path.insert(0,a.deps)
import vtk
from PIL import Image,ImageDraw,ImageFont
root=Path(__file__).resolve().parents[1]
base=root/'docs/hardware/river-stone/iphone-mount';out=base/'shoreline-trial-v1'
def stl(path):
    reader=vtk.vtkSTLReader();reader.SetFileName(str(path));reader.Update();return reader.GetOutput()
frame=stl(out/'shoreline-frame.stl');shell=stl(base/'shell-study-v3/shell.stl')
def render(poly,camera,focus,scale,up,path,air=False):
    ren=vtk.vtkRenderer();ren.SetBackground(.953,.941,.914)
    normals=vtk.vtkPolyDataNormals();normals.SetInputData(poly);normals.SetFeatureAngle(40);normals.Update()
    mapper=vtk.vtkPolyDataMapper();mapper.SetInputConnection(normals.GetOutputPort())
    actor=vtk.vtkActor();actor.SetMapper(mapper);actor.GetProperty().SetColor(.83,.80,.72);actor.GetProperty().SetInterpolationToPhong();ren.AddActor(actor)
    if poly is shell or (poly is frame and not air):
        glass=vtk.vtkPlaneSource()
        corners=[(-75.45,-37.85,1.2),(75.45,-37.85,1.2),(-75.45,37.85,1.2)]
        if poly is shell:
            s,c=math.sin(math.radians(50)),math.cos(math.radians(50))
            corners=[(-x,c*y+s*z-55+37.85*c-1.6*s,s*y-c*z+36+37.85*s+1.6*c) for x,y,z in corners]
        glass.SetOrigin(*corners[0]);glass.SetPoint1(*corners[1]);glass.SetPoint2(*corners[2])
        gm=vtk.vtkPolyDataMapper();gm.SetInputConnection(glass.GetOutputPort());ga=vtk.vtkActor();ga.SetMapper(gm);ga.GetProperty().SetColor(.09,.15,.14);ren.AddActor(ga)
    if air:
        cube=vtk.vtkCubeSource();cube.SetBounds(63.3,70.2,-5,5,-.3,1.2)
        m=vtk.vtkPolyDataMapper();m.SetInputConnection(cube.GetOutputPort());ac=vtk.vtkActor();ac.SetMapper(m);ac.GetProperty().SetColor(.08,.48,.68);ac.GetProperty().SetOpacity(.55);ren.AddActor(ac)
    cam=ren.GetActiveCamera();cam.SetPosition(*camera);cam.SetFocalPoint(*focus);cam.SetViewUp(*up);cam.ParallelProjectionOn();cam.SetParallelScale(scale)
    window=vtk.vtkRenderWindow();window.SetOffScreenRendering(1);window.AddRenderer(ren);window.SetSize(1000,680);window.Render()
    capture=vtk.vtkWindowToImageFilter();capture.SetInput(window);capture.Update();writer=vtk.vtkPNGWriter();writer.SetFileName(str(path));writer.SetInputConnection(capture.GetOutputPort());writer.Write();window.Finalize()
panels=[(shell,(230,-450,300),(0,0,48),92,(0,0,1),'Shell v3 / actual exported geometry',False),
        (frame,(30,-8,-21),(67,0,-.1),12,(0,1,0),'Inner left lip / side-entry microphone mouth',False),
        (frame,(50,-30,80),(67,0,1),19,(0,1,0),'Underside / blue shows the clear air volume',True),
        (frame,(-45,-140,-190),(0,0,4),70,(0,1,0),'Combined aperture and rear-retainer trial',False)]
board=Image.new('RGB',(2000,1530),'#f3f0e9');d=ImageDraw.Draw(board)
font=lambda n:ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',n)
d.text((35,20),'River Stone / approved shoreline implemented for physical trial',font=font(37),fill='#253a36')
for i,(poly,camera,focus,scale,up,label,air) in enumerate(panels):
    path=out/f'cad-view-{i}.png';render(poly,camera,focus,scale,up,path,air)
    x=(i%2)*1000;y=90+(i//2)*700;board.paste(Image.open(path),(x,y));d.rectangle((x,y+625,x+1000,y+680),fill='#f3f0e9');d.text((x+25,y+635),label,font=font(25),fill='#253a36')
d.text((35,1490),'Zero spacers. 1.5 mm rise; 10 x 1.5 mm clear inlet. Physical concealment, retention and voice tests remain open.',font=font(23),fill='#253a36')
board.save(out/'cad-review.png');print(out/'cad-review.png')
