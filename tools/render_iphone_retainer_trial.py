"""Render the actual trial STL assembly with keeper bars lifted for clarity."""
from pathlib import Path
import argparse,sys
p=argparse.ArgumentParser();p.add_argument('--deps',required=True);a=p.parse_args();sys.path.insert(0,a.deps)
import vtk
from PIL import Image,ImageDraw,ImageFont
out=Path(__file__).resolve().parents[1]/'docs/hardware/river-stone/iphone-mount/retainer-trial-v1'
ren=vtk.vtkRenderer();ren.SetBackground(.953,.941,.914)
def actor(source,color,shift=(0,0,0)):
    mapper=vtk.vtkPolyDataMapper();mapper.SetInputConnection(source.GetOutputPort())
    obj=vtk.vtkActor();obj.SetMapper(mapper);obj.SetPosition(*shift);obj.GetProperty().SetColor(*color);ren.AddActor(obj)
reader=vtk.vtkSTLReader();reader.SetFileName(str(out/'retainer-frame.stl'));actor(reader,(.77,.74,.67))
for x in (-35,0):
    bar=vtk.vtkSTLReader();bar.SetFileName(str(out/'keeper-bar.stl'));actor(bar,(.24,.51,.41),(x,0,20))
    for y in (-34,34):
        pad=vtk.vtkCubeSource();pad.SetXLength(10);pad.SetYLength(4);pad.SetZLength(2);actor(pad,(.82,.48,.20),(x,y,19))
camera=ren.GetActiveCamera();camera.SetPosition(160,-220,300);camera.SetFocalPoint(0,0,5);camera.SetViewUp(0,0,1);camera.ParallelProjectionOn();camera.SetParallelScale(94)
window=vtk.vtkRenderWindow();window.SetOffScreenRendering(1);window.AddRenderer(ren);window.SetSize(950,760);window.Render()
capture=vtk.vtkWindowToImageFilter();capture.SetInput(window);capture.Update()
writer=vtk.vtkPNGWriter();writer.SetInputConnection(capture.GetOutputPort());writer.SetFileName(str(out/'fixture-view.png'));writer.Write();window.Finalize()
im=Image.new('RGB',(1450,900),'#f3f0e9');im.paste(Image.open(out/'fixture-view.png'),(0,80));d=ImageDraw.Draw(im)
font=lambda n:ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',n)
d.text((35,20),'Rear-retainer trial / zero front spacers',font=font(32),fill='#283638')
d.multiline_text((940,170),'Actual trial geometry\nBars raised for clarity\n\n1 open mounting frame\n2 identical keeper bars\n4 M3 x 10 screws\n4 standard M3 nuts\n4 soft rear pads\n\nPads: 10 x 4 x 2 mm\nCentres: 34 mm each side\nof each bar centre\n\nNo front spacers.\nKeep the tested phone fit.',font=font(23),fill='#283638',spacing=12)
d.text((35,835),'Test nut fit empty first. Rear pad pressure needs a physical trial; do not force the screws.',font=font(23),fill='#283638')
im.save(out/'assembly-preview.png')
print(out/'assembly-preview.png')
