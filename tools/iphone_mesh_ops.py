"""Double-precision local mesh Booleans; no volume-guard bypass or voxel remeshing."""
import numpy as np
import trimesh
from manifold3d import Manifold, Mesh64, Error

def manifold(mesh):
    if not mesh.is_volume:
        raise ValueError('Input must be a closed, consistently wound positive volume')
    result = Manifold(Mesh64(np.array(mesh.vertices, dtype=np.float64, order="C", copy=True),
                             np.array(mesh.faces, dtype=np.uint64, order="C", copy=True)))
    if result.status() != Error.NoError:
        raise ValueError(str(result.status()))
    return result

def mesh(result):
    if result.status() != Error.NoError:
        raise ValueError(str(result.status()))
    raw = result.to_mesh64()
    return trimesh.Trimesh(vertices=raw.vert_properties, faces=raw.tri_verts, process=False)

def boolean(a, b, operation):
    aa, bb = manifold(a), manifold(b)
    return mesh({'difference': lambda: aa-bb, 'union': lambda: aa+bb,
                 'intersection': lambda: aa^bb}[operation]())

def simplify(source, tolerance=.002):
    # Surface simplification bound is 2 microns, far below the source tessellation.
    return mesh(manifold(source).simplify(tolerance))
