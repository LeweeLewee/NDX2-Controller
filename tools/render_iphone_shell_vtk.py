"""Offscreen rendering of the actual study meshes, without changing print geometry."""
from pathlib import Path
import argparse,sys,json
p=argparse.ArgumentParser();p.add_argument('--deps',required=True);a=p.parse_args();sys.path.insert(0,a.deps)
import vtk
from PIL import Image,ImageDraw,ImageFont
root=Path(__file__).resolve().parents[1]
out=root/'docs/hardware/river-stone/iphone-mount/shell-study-v2'
data=json.loads((out/'preview-meshes.json').read_text())
colors={'shell':(.74,.70,.62),'section':(.74,.70,.62),'phone':(.1,.17,.19),'bank':(.48,.64,.40),'cover':(.52,.53,.51),'keeper--35':(.30,.56,.44),'keeper-0':(.30,.56,.44)}
def render(names,camera,focus,path):
    ren=vtk.vtkRenderer();ren.SetBackground(.953,.941,.914)
    for name in names:
        pts=vtk.vtkPoints()
        for v in data[name]['vertices']:pts.InsertNextPoint(*v)
        cells=vtk.vtkCellArray()
        for f in data[name]['faces']:
            cells.InsertNextCell(3)
            for i in f:cells.InsertCellPoint(int(i))
        poly=vtk.vtkPolyData();poly.SetPoints(pts);poly.SetPolys(cells)
        mapper=vtk.vtkPolyDataMapper();mapper.SetInputData(poly)
        actor=vtk.vtkActor();actor.SetMapper(mapper);actor.GetProperty().SetColor(*colors[name]);actor.GetProperty().SetInterpolationToFlat();ren.AddActor(actor)
    cam=ren.GetActiveCamera();cam.SetPosition(*camera);cam.SetFocalPoint(*focus);cam.SetViewUp(0,0,1);cam.ParallelProjectionOn();cam.SetParallelScale(120)
    window=vtk.vtkRenderWindow();window.SetOffScreenRendering(1);window.AddRenderer(ren);window.SetSize(800,550);window.Render()
    capture=vtk.vtkWindowToImageFilter();capture.SetInput(window);capture.Update()
    writer=vtk.vtkPNGWriter();writer.SetFileName(str(path));writer.SetInputConnection(capture.GetOutputPort());writer.Write();window.Finalize()
panels=[(['shell','phone'],(230,-450,300),(0,0,45),'Front / zero-spacer phone seating'),(['shell','keeper--35','keeper-0'],(210,-320,-430),(0,0,45),'Underside / rear keepers installed'),(['section','phone','bank','cover'],(450,0,55),(0,0,50),'Centre section / phone, bank and cover')]
canvas=Image.new('RGB',(1600,1200),'#f3f0e9');draw=ImageDraw.Draw(canvas)
font=ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',23)
draw.text((30,15),'River Stone / zero-spacer engineering study - actual mesh geometry',font=font,fill='#283638')
for i,(names,camera,focus,label) in enumerate(panels):
    path=out/f'view-{i}.png';render(names,camera,focus,path)
    x=(i%2)*800;y=65+(i//2)*550
    canvas.paste(Image.open(path),(x,y));draw.text((x+25,y+510),label,font=font,fill='#283638')
draw.multiline_text((825,720),'Two removable rear keeper bars\nZero front spacers; padded rear contact\nBank removed before phone service\n\nGeometry checks do not prove\nclamping pressure or microphone pickup.',font=font,fill='#283638',spacing=14)
canvas.save(out/'assembly-preview.png')
print(out/'assembly-preview.png')
