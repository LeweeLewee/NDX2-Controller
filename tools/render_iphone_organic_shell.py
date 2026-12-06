"""Same-light before/after renders of actual STL geometry for exterior review."""
from pathlib import Path
import argparse,math,sys
p=argparse.ArgumentParser();p.add_argument('--deps',required=True);a=p.parse_args();sys.path.insert(0,a.deps)
import vtk
import numpy as np
from vtk.util.numpy_support import numpy_to_vtk, numpy_to_vtkIdTypeArray, vtk_to_numpy
sys.path.insert(0,str(Path(__file__).resolve().parents[3]/"output/crescent-mockup-v1/.deps"))
import trimesh
from PIL import Image,ImageDraw,ImageFont
ROOT=Path(__file__).resolve().parents[1];BASE=ROOT/'docs/hardware/river-stone/iphone-mount';OUT=BASE/'shell-study-v4'
s,c=math.sin(math.radians(50)),math.cos(math.radians(50))
origin=(0,-55+37.85*c-1.6*s,36+37.85*s+1.6*c)
def point(x,y,z):return (-x,origin[1]+c*y+s*z,origin[2]+s*y-c*z)
def render(revision,camera,focus,scale,path):
    ren=vtk.vtkRenderer();ren.SetBackground(.945,.933,.906)
    m=trimesh.load_mesh(BASE/revision/'shell.stl',process=True)
    points=vtk.vtkPoints();points.SetData(numpy_to_vtk(m.vertices,deep=True))
    cells=vtk.vtkCellArray();cells.SetCells(len(m.faces),numpy_to_vtkIdTypeArray(np.c_[np.full(len(m.faces),3),m.faces].astype(np.int64).ravel(),deep=True))
    poly=vtk.vtkPolyData();poly.SetPoints(points);poly.SetPolys(cells)
    normals=vtk.vtkPolyDataNormals();normals.SetInputData(poly);normals.SetFeatureAngle(40)
    normals.Update();display=normals.GetOutput()
    # Angle-weighted normals on the sharp-edge-split mesh avoid lighting bias
    # from very unequal tessellation sizes; vertex positions remain unchanged.
    dv=vtk_to_numpy(display.GetPoints().GetData());df=vtk_to_numpy(display.GetPolys().GetData()).reshape(-1,4)[:,1:]
    weighted=trimesh.Trimesh(vertices=dv,faces=df,process=False).vertex_normals
    display.GetPointData().SetNormals(numpy_to_vtk(weighted,deep=True))
    mapper=vtk.vtkPolyDataMapper();mapper.SetInputData(display);ac=vtk.vtkActor();ac.SetMapper(mapper)
    ac.GetProperty().SetColor(.9,.86,.77);ac.GetProperty().SetInterpolationToPhong();ac.GetProperty().SetSpecular(.06);ac.GetProperty().SetSpecularPower(24);ac.GetProperty().SetAmbient(.22);ac.GetProperty().SetDiffuse(.75);ren.AddActor(ac)
    plane=vtk.vtkPlaneSource();plane.SetOrigin(*point(-75.45,-37.85,1.2));plane.SetPoint1(*point(75.45,-37.85,1.2));plane.SetPoint2(*point(-75.45,37.85,1.2))
    mp=vtk.vtkPolyDataMapper();mp.SetInputConnection(plane.GetOutputPort());glass=vtk.vtkActor();glass.SetMapper(mp);glass.GetProperty().SetColor(.08,.15,.13);ren.AddActor(glass)
    light=vtk.vtkLight();light.SetLightTypeToSceneLight();light.SetPosition(-160,-260,360);light.SetFocalPoint(0,0,50);light.SetIntensity(.8);ren.AddLight(light)
    fill=vtk.vtkLight();fill.SetLightTypeToSceneLight();fill.SetPosition(200,-100,150);fill.SetFocalPoint(0,0,50);fill.SetIntensity(.45);ren.AddLight(fill)
    cam=ren.GetActiveCamera();cam.SetPosition(*camera);cam.SetFocalPoint(*focus);cam.SetViewUp(0,0,1);cam.ParallelProjectionOn();cam.SetParallelScale(scale)
    window=vtk.vtkRenderWindow();window.SetOffScreenRendering(1);window.AddRenderer(ren);window.SetSize(1100,750);window.Render()
    cap=vtk.vtkWindowToImageFilter();cap.SetInput(window);cap.Update();w=vtk.vtkPNGWriter();w.SetFileName(str(path));w.SetInputConnection(cap.GetOutputPort());w.Write();window.Finalize()
views=[('shell-study-v3',(120,-500,215),(0,-2,49),91,'before.png','Previous STL / broad planar face'),
       ('shell-study-v4',(120,-500,215),(0,-2,49),91,'after.png','Rebuilt STL / curved banks into rounded shoulders'),
       ('shell-study-v4',(-160,-500,205),(0,-2,49),91,'opposite-view.png','Rebuilt STL / opposite seated angle'),
       ('shell-study-v4',(-270,-280,230),point(65,15,-2),36,'lip-detail.png','Actual STL close-up / curved left bank and opening')]
im=Image.new('RGB',(2200,1710),'#f1eee7');d=ImageDraw.Draw(im)
font=lambda n:ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',n)
d.text((35,25),'River Stone / exterior rebuilt in the mesh',font=font(42),fill='#263833')
d.text((35,82),'Actual exported geometry, shown with identical lighting and a plain material.',font=font(26),fill='#263833')
for i,(rev,cam,focus,scale,file,label) in enumerate(views):
    path=OUT/file;render(rev,cam,focus,scale,path);x=(i%2)*1100;y=140+(i//2)*760
    im.paste(Image.open(path),(x,y));d.rectangle((x,y+690,x+1100,y+750),fill='#f1eee7');d.text((x+25,y+705),label,font=font(26),fill='#263833')
d.text((35,1668),'Approved opening and phone seating retained. The curved surface shown here is present in the exported STL.',font=font(26),fill='#263833')
im.save(OUT/'organic-exterior-review.png');print(OUT/'organic-exterior-review.png')
