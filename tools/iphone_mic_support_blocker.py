"""Add a removable-support exclusion volume to an Orca/Bambu 3MF project.

This is a slicer modifier, not a change to the shell or its acoustic passage.
The subsequent slice must independently pass the actual-toolpath air check.
"""
import math,zipfile,xml.etree.ElementTree as ET
import numpy as np,trimesh

def add_blocker(source,target,assembly_to_print,phone_pose=None):
    ns='http://schemas.microsoft.com/3dmanufacturing/core/2015/02'
    prod='http://schemas.microsoft.com/3dmanufacturing/production/2015/06'
    ET.register_namespace('',ns);ET.register_namespace('p',prod)
    with zipfile.ZipFile(source) as z:files={n:z.read(n) for n in z.namelist()}
    root=ET.fromstring(files['3D/3dmodel.model'])
    obj=root.find('.//{'+ns+'}object');components=obj.find('{'+ns+'}components')
    assert obj.get('id')=='2' and len(components)==1,'Unexpected source project structure'
    component=ET.SubElement(components,'{'+ns+'}component',{
        '{'+prod+'}path':'/3D/Objects/microphone-blocker.model','objectid':'3',
        'transform':'1 0 0 0 1 0 0 0 1 0 0 0'})
    s,c=math.sin(math.radians(50)),math.cos(math.radians(50))
    pose=trimesh.transformations.translation_matrix((0,-55+37.85*c-1.6*s,36+37.85*s+1.6*c)) @ trimesh.transformations.rotation_matrix(math.radians(50),(1,0,0)) @ trimesh.transformations.rotation_matrix(math.pi,(0,1,0))
    if phone_pose is not None:pose=np.array(phone_pose)
    lo=np.array([61.8,-6.5,-2.5]);hi=np.array([72.,6.5,3.])
    box=trimesh.creation.box(hi-lo);box.apply_translation((lo+hi)/2);box.apply_transform(np.array(assembly_to_print)@pose)
    model=ET.Element('{'+ns+'}model',{'unit':'millimeter'})
    resources=ET.SubElement(model,'{'+ns+'}resources');part=ET.SubElement(resources,'{'+ns+'}object',{'id':'3','type':'model'})
    mesh=ET.SubElement(part,'{'+ns+'}mesh');vertices=ET.SubElement(mesh,'{'+ns+'}vertices');triangles=ET.SubElement(mesh,'{'+ns+'}triangles')
    for x,y,z in box.vertices:ET.SubElement(vertices,'{'+ns+'}vertex',{'x':str(x),'y':str(y),'z':str(z)})
    for i,j,k in box.faces:ET.SubElement(triangles,'{'+ns+'}triangle',{'v1':str(i),'v2':str(j),'v3':str(k)})
    ET.SubElement(model,'{'+ns+'}build')
    files['3D/Objects/microphone-blocker.model']=ET.tostring(model,encoding='utf-8',xml_declaration=True)
    files['3D/3dmodel.model']=ET.tostring(root,encoding='utf-8',xml_declaration=True)
    config=ET.fromstring(files['Metadata/model_settings.config']);objconfig=config.find('object')
    modifier=ET.SubElement(objconfig,'part',{'id':'3','subtype':'support_blocker'})
    for k,v in [('name','MICROPHONE - keep support out'),('matrix','1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1')]:
        ET.SubElement(modifier,'metadata',{'key':k,'value':v})
    ET.SubElement(modifier,'mesh_stat',{'edges_fixed':'0','degenerate_facets':'0','facets_removed':'0','facets_reversed':'0','backwards_edges':'0'})
    files['Metadata/model_settings.config']=ET.tostring(config,encoding='utf-8',xml_declaration=True)
    relpath='3D/_rels/3dmodel.model.rels'
    if relpath in files:
        rel=ET.fromstring(files[relpath]);rns=rel.tag.split('}')[0]+'}'
        ET.register_namespace('',rns[1:-1])
        ET.SubElement(rel,rns+'Relationship',{'Id':'mic-support-blocker','Type':'http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel','Target':'/3D/Objects/microphone-blocker.model'})
        files[relpath]=ET.tostring(rel,encoding='utf-8',xml_declaration=True)
    with zipfile.ZipFile(target,'w',zipfile.ZIP_DEFLATED) as z:
        for name,data in files.items():z.writestr(name,data)
    return {'local_phone_bounds_mm':[lo.tolist(),hi.tolist()],'purpose':'Exclude support from the acoustic passage; roof still requires actual print observation'}
