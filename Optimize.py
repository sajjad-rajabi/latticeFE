from part import *
from material import *
from section import *
from assembly import *
from step import *
from interaction import *
from load import *
from mesh import *
from optimization import *
from job import *
from sketch import *
from visualization import *
from connectorBehavior import *


diameter= [1,1.3 , 1.6]

for k in range(len(diameter)):
    model_name = 'Model-' + str(k+1)
    mdb.Model(name=model_name, modelType=STANDARD_EXPLICIT)
 
    # rigid plates
    mdb.models[model_name].ConstrainedSketch(name='__profile__', sheetSize=100.0)
    mdb.models[model_name].sketches['__profile__'].Line(point1=(-25.0, 0.0), point2=(
        25.0, 0.0))
    mdb.models[model_name].sketches['__profile__'].HorizontalConstraint(
        addUndoState=False, entity=
        mdb.models[model_name].sketches['__profile__'].geometry[2])
    mdb.models[model_name].sketches['__profile__'].ObliqueDimension(textPoint=(
        0.581701278686523, 2.57168483734131), value=50.0, vertex1=
        mdb.models[model_name].sketches['__profile__'].vertices[0], vertex2=
        mdb.models[model_name].sketches['__profile__'].vertices[1])
    mdb.models[model_name].Part(dimensionality=THREE_D, name='Fixed_Die', type=
        ANALYTIC_RIGID_SURFACE)
    mdb.models[model_name].parts['Fixed_Die'].AnalyticRigidSurfExtrude(depth=50.0, 
        sketch=mdb.models[model_name].sketches['__profile__'])
    del mdb.models[model_name].sketches['__profile__']
    mdb.models[model_name].parts['Fixed_Die'].ReferencePoint(point=(0.0, 0.0, 0.0))
    mdb.models[model_name].Part(name='Moving_Die', objectToCopy=
        mdb.models[model_name].parts['Fixed_Die'])
    

   # SC unit
    mdb.models[model_name].ConstrainedSketch(name='__sweep__', sheetSize=50.0)
    mdb.models[model_name].sketches['__sweep__'].rectangle(point1=(2.0, 2.0), 
        point2=(-2.0, -2.0))

    mdb.models[model_name].ConstrainedSketch(name='__profile__', sheetSize=50.0, 
        transform=(0.0, 1.0, 0.0, 0.0, 0.0, 1.0, 1.0, 0.0, 0.0, 2.0, 2.0, 0.0))
    mdb.models[model_name].sketches['__profile__'].ConstructionLine(point1=(-25.0, 
        0.0), point2=(25.0, 0.0))
    mdb.models[model_name].sketches['__profile__'].ConstructionLine(point1=(0.0, 
        -25.0), point2=(0.0, 25.0))
    mdb.models[model_name].sketches['__profile__'].CircleByCenterPerimeter(center=(
        0.0, 0.0), point1=(diameter[k]/2.0, 0.0))
    mdb.models[model_name].Part(dimensionality=THREE_D, name='sweeped face', type=
        DEFORMABLE_BODY)
    mdb.models[model_name].parts['sweeped face'].BaseSolidSweep(path=
        mdb.models[model_name].sketches['__sweep__'], sketch=
        mdb.models[model_name].sketches['__profile__'])
    del mdb.models[model_name].sketches['__profile__']
    del mdb.models[model_name].sketches['__sweep__']
    mdb.models[model_name].rootAssembly.DatumCsysByDefault(CARTESIAN)
    mdb.models[model_name].rootAssembly.Instance(dependent=ON, name='sweeped face-1'
        , part=mdb.models[model_name].parts['sweeped face'])
    mdb.models[model_name].rootAssembly.Instance(dependent=ON, name='sweeped face-2'
        , part=mdb.models[model_name].parts['sweeped face'])
    mdb.models[model_name].rootAssembly.Instance(dependent=ON, name='sweeped face-3'
        , part=mdb.models[model_name].parts['sweeped face'])
    mdb.models[model_name].rootAssembly.rotate(angle=90.0, axisDirection=(0.0, 2.0, 
        0.0), axisPoint=(2.0, 0.0, 0.0), instanceList=('sweeped face-3', ))
    mdb.models[model_name].rootAssembly.LinearInstancePattern(direction1=(-1.0, 0.0, 
        0.0), direction2=(0.0, 1.0, 0.0), instanceList=('sweeped face-3', ), 
        number1=2, number2=1, spacing1=4.0, spacing2=5.3)
    mdb.models[model_name].rootAssembly.translate(instanceList=('sweeped face-2', ), 
        vector=(0.0, 0.0, 4.0))
    mdb.models[model_name].rootAssembly.InstanceFromBooleanMerge(domain=GEOMETRY, 
        instances=(mdb.models[model_name].rootAssembly.instances['sweeped face-1'], 
        mdb.models[model_name].rootAssembly.instances['sweeped face-2'], 
        mdb.models[model_name].rootAssembly.instances['sweeped face-3'], 
        mdb.models[model_name].rootAssembly.instances['sweeped face-3-lin-2-1']), 
        name='SC-Unit', originalInstances=SUPPRESS)
    mdb.models[model_name].parts['SC-Unit'].DatumPlaneByThreePoints(point1=
        mdb.models[model_name].parts['SC-Unit'].vertices[48], point2=
        mdb.models[model_name].parts['SC-Unit'].vertices[38], point3=
        mdb.models[model_name].parts['SC-Unit'].vertices[25])
    mdb.models[model_name].parts['SC-Unit'].DatumPlaneByThreePoints(point1=
        mdb.models[model_name].parts['SC-Unit'].vertices[50], point2=
        mdb.models[model_name].parts['SC-Unit'].vertices[30], point3=
        mdb.models[model_name].parts['SC-Unit'].vertices[45])
    mdb.models[model_name].ConstrainedSketch(gridSpacing=0.5, name='__profile__', 
        sheetSize=20.19, transform=
        mdb.models[model_name].parts['SC-Unit'].MakeSketchTransform(
        sketchPlane=mdb.models[model_name].parts['SC-Unit'].datums[2], 
        sketchPlaneSide=SIDE1, 
        sketchUpEdge=mdb.models[model_name].parts['SC-Unit'].edges[116], 
        sketchOrientation=RIGHT, origin=(0.0, 2.65, 2.0)))
    mdb.models[model_name].parts['SC-Unit'].projectReferencesOntoSketch(filter=
        COPLANAR_EDGES, sketch=mdb.models[model_name].sketches['__profile__'])
    mdb.models[model_name].sketches['__profile__'].rectangle(point1=(2.0, 2.0), 
        point2=(-2.0, -2.0))
    mdb.models[model_name].sketches['__profile__'].rectangle(point1=(10.0, 10.0), 
        point2=(-10.0, -10.0))
    mdb.models[model_name].parts['SC-Unit'].CutExtrude(flipExtrudeDirection=OFF, 
        sketch=mdb.models[model_name].sketches['__profile__'], sketchOrientation=
        RIGHT, sketchPlane=mdb.models[model_name].parts['SC-Unit'].datums[2], 
        sketchPlaneSide=SIDE1, sketchUpEdge=
        mdb.models[model_name].parts['SC-Unit'].edges[116])
    del mdb.models[model_name].sketches['__profile__']
    mdb.models[model_name].ConstrainedSketch(gridSpacing=0.5, name='__profile__', 
        sheetSize=20.19, transform=
        mdb.models[model_name].parts['SC-Unit'].MakeSketchTransform(
        sketchPlane=mdb.models[model_name].parts['SC-Unit'].datums[3], 
        sketchPlaneSide=SIDE1, 
        sketchUpEdge=mdb.models[model_name].parts['SC-Unit'].edges[7], 
        sketchOrientation=RIGHT, origin=(0.0, 0.0, 4.65)))
    mdb.models[model_name].parts['SC-Unit'].projectReferencesOntoSketch(filter=
        COPLANAR_EDGES, sketch=mdb.models[model_name].sketches['__profile__'])
    mdb.models[model_name].sketches['__profile__'].rectangle(point1=(2.0, 2.0), 
        point2=(-2.0, -2.0))
    mdb.models[model_name].sketches['__profile__'].rectangle(point1=(10.0, 10.0), 
        point2=(-10.0, -10.0))
    mdb.models[model_name].parts['SC-Unit'].CutExtrude(flipExtrudeDirection=OFF, 
        sketch=mdb.models[model_name].sketches['__profile__'], sketchOrientation=
        RIGHT, sketchPlane=mdb.models[model_name].parts['SC-Unit'].datums[3], 
        sketchPlaneSide=SIDE1, sketchUpEdge=
        mdb.models[model_name].parts['SC-Unit'].edges[7])
    del mdb.models[model_name].sketches['__profile__']

    #  material definition

    mdb.models[model_name].Material(name='Stainless Steel 316L')
    mdb.models[model_name].materials['Stainless Steel 316L'].Density(table=
        ((8e-09, ), ))
    mdb.models[model_name].materials['Stainless Steel 316L'].Elastic(table=
        ((167000.0, 0.3), ))
    mdb.models[model_name].materials['Stainless Steel 316L'].Plastic(table=
        ((440.0, 0.0), ))
    mdb.models[model_name].HomogeneousSolidSection(material=
        'Stainless Steel 316L', name='Section-1', thickness=None)
    mdb.models[model_name].parts['SC-Unit'].Set(cells=
        mdb.models[model_name].parts['SC-Unit'].cells.getSequenceFromMask(
        ('[#1 ]', ), ), name='SC Whole')
    mdb.models[model_name].parts['SC-Unit'].SectionAssignment(
        offset=0.0, offsetField='', offsetType=MIDDLE_SURFACE, region=
        mdb.models[model_name].parts['SC-Unit'].sets['SC Whole']
        , sectionName='Section-1', thicknessAssignment=FROM_SECTION)

   # Assembly
    mdb.models[model_name].rootAssembly.regenerate()
    mdb.models[model_name].rootAssembly.Instance(dependent=ON, name='Fixed_Die-1', 
        part=mdb.models[model_name].parts['Fixed_Die'])
    mdb.models[model_name].rootAssembly.Instance(dependent=ON, name='Moving_Die-1', 
        part=mdb.models[model_name].parts['Moving_Die'])
    mdb.models[model_name].rootAssembly.translate(instanceList=('Fixed_Die-1', ), 
        vector=(0.0, -2.0, 0.0))
    mdb.models[model_name].rootAssembly.translate(instanceList=('Moving_Die-1', ), 
        vector=(0.0, 2.0, 0.0))
    mdb.models[model_name].rootAssembly.translate(instanceList=('SC-Unit-1', ), 
        vector=(0.0, 0.0, -2.0))

    mdb.models[model_name].rootAssembly.LinearInstancePattern(direction1=(1.0, 0.0, 
        0.0), direction2=(0.0, 1.0, 0.0), instanceList=('SC-Unit-1', ), number1=5, 
        number2=5, spacing1=4.0, spacing2=4.0)
    mdb.models[model_name].rootAssembly.rotate(angle=90.0, axisDirection=(10.0, 0.0, 
        0.0), axisPoint=(0.0, 0.0, 0.0), instanceList=('SC-Unit-1-lin-1-2', 
        'SC-Unit-1-lin-1-3', 'SC-Unit-1-lin-1-4', 'SC-Unit-1-lin-1-5', 
        'SC-Unit-1-lin-2-1', 'SC-Unit-1-lin-2-2', 'SC-Unit-1-lin-2-3', 
        'SC-Unit-1-lin-2-4', 'SC-Unit-1-lin-2-5', 'SC-Unit-1-lin-3-1', 
        'SC-Unit-1-lin-3-2', 'SC-Unit-1-lin-3-3', 'SC-Unit-1-lin-3-4', 
        'SC-Unit-1-lin-3-5', 'SC-Unit-1-lin-4-1', 'SC-Unit-1-lin-4-2', 
        'SC-Unit-1-lin-4-3', 'SC-Unit-1-lin-4-4', 'SC-Unit-1-lin-4-5', 
        'SC-Unit-1-lin-5-1', 'SC-Unit-1-lin-5-2', 'SC-Unit-1-lin-5-3', 
        'SC-Unit-1-lin-5-4', 'SC-Unit-1-lin-5-5'))
    mdb.models[model_name].rootAssembly.LinearInstancePattern(direction1=(1.0, 0.0, 
        0.0), direction2=(0.0, 1.0, 0.0), instanceList=('SC-Unit-1', 
        'SC-Unit-1-lin-1-2', 'SC-Unit-1-lin-1-3', 'SC-Unit-1-lin-1-4', 
        'SC-Unit-1-lin-1-5', 'SC-Unit-1-lin-2-1', 'SC-Unit-1-lin-2-2', 
        'SC-Unit-1-lin-2-3', 'SC-Unit-1-lin-2-4', 'SC-Unit-1-lin-2-5', 
        'SC-Unit-1-lin-3-1', 'SC-Unit-1-lin-3-2', 'SC-Unit-1-lin-3-3', 
        'SC-Unit-1-lin-3-4', 'SC-Unit-1-lin-3-5', 'SC-Unit-1-lin-4-1', 
        'SC-Unit-1-lin-4-2', 'SC-Unit-1-lin-4-3', 'SC-Unit-1-lin-4-4', 
        'SC-Unit-1-lin-4-5', 'SC-Unit-1-lin-5-1', 'SC-Unit-1-lin-5-2', 
        'SC-Unit-1-lin-5-3', 'SC-Unit-1-lin-5-4', 'SC-Unit-1-lin-5-5'), number1=1, 
        number2=5, spacing1=20.0, spacing2=4.0)
    mdb.models[model_name].rootAssembly.translate(instanceList=('SC-Unit-1', 
        'SC-Unit-1-lin-1-2', 'SC-Unit-1-lin-1-3', 'SC-Unit-1-lin-1-4', 
        'SC-Unit-1-lin-1-5', 'SC-Unit-1-lin-2-1', 'SC-Unit-1-lin-2-2', 
        'SC-Unit-1-lin-2-3', 'SC-Unit-1-lin-2-4', 'SC-Unit-1-lin-2-5', 
        'SC-Unit-1-lin-3-1', 'SC-Unit-1-lin-3-2', 'SC-Unit-1-lin-3-3', 
        'SC-Unit-1-lin-3-4', 'SC-Unit-1-lin-3-5', 'SC-Unit-1-lin-4-1', 
        'SC-Unit-1-lin-4-2', 'SC-Unit-1-lin-4-3', 'SC-Unit-1-lin-4-4', 
        'SC-Unit-1-lin-4-5', 'SC-Unit-1-lin-5-1', 'SC-Unit-1-lin-5-2', 
        'SC-Unit-1-lin-5-3', 'SC-Unit-1-lin-5-4', 'SC-Unit-1-lin-5-5', 
        'SC-Unit-1-lin-1-2-1', 'SC-Unit-1-lin-1-3-1', 'SC-Unit-1-lin-1-4-1', 
        'SC-Unit-1-lin-1-5-1', 'SC-Unit-1-lin-1-2-lin-1-2', 
        'SC-Unit-1-lin-1-2-lin-1-3', 'SC-Unit-1-lin-1-2-lin-1-4', 
        'SC-Unit-1-lin-1-2-lin-1-5', 'SC-Unit-1-lin-1-4-lin-1-2', 
        'SC-Unit-1-lin-1-4-lin-1-3', 'SC-Unit-1-lin-1-4-lin-1-4', 
        'SC-Unit-1-lin-1-4-lin-1-5', 'SC-Unit-1-lin-2-2-lin-1-2', 
        'SC-Unit-1-lin-2-2-lin-1-3', 'SC-Unit-1-lin-2-2-lin-1-4', 
        'SC-Unit-1-lin-2-2-lin-1-5', 'SC-Unit-1-lin-2-4-lin-1-2', 
        'SC-Unit-1-lin-2-4-lin-1-3', 'SC-Unit-1-lin-2-4-lin-1-4', 
        'SC-Unit-1-lin-2-4-lin-1-5', 'SC-Unit-1-lin-3-2-lin-1-2', 
        'SC-Unit-1-lin-3-2-lin-1-3', 'SC-Unit-1-lin-3-2-lin-1-4', 
        'SC-Unit-1-lin-3-2-lin-1-5', 'SC-Unit-1-lin-4-2-lin-1-2', 
        'SC-Unit-1-lin-4-2-lin-1-3', 'SC-Unit-1-lin-4-2-lin-1-4', 
        'SC-Unit-1-lin-4-2-lin-1-5', 'SC-Unit-1-lin-4-4-lin-1-2', 
        'SC-Unit-1-lin-4-4-lin-1-3', 'SC-Unit-1-lin-4-4-lin-1-4', 
        'SC-Unit-1-lin-4-4-lin-1-5', 'SC-Unit-1-lin-3-4-lin-1-2', 
        'SC-Unit-1-lin-3-4-lin-1-3', 'SC-Unit-1-lin-3-4-lin-1-4', 
        'SC-Unit-1-lin-3-4-lin-1-5', 'SC-Unit-1-lin-5-2-lin-1-2', 
        'SC-Unit-1-lin-5-2-lin-1-3', 'SC-Unit-1-lin-5-2-lin-1-4', 
        'SC-Unit-1-lin-5-2-lin-1-5', 'SC-Unit-1-lin-5-4-lin-1-2', 
        'SC-Unit-1-lin-5-4-lin-1-3', 'SC-Unit-1-lin-5-4-lin-1-4', 
        'SC-Unit-1-lin-5-4-lin-1-5', 'SC-Unit-1-lin-1-3-lin-1-2', 
        'SC-Unit-1-lin-1-3-lin-1-3', 'SC-Unit-1-lin-1-3-lin-1-4', 
        'SC-Unit-1-lin-1-3-lin-1-5', 'SC-Unit-1-lin-1-5-lin-1-2', 
        'SC-Unit-1-lin-1-5-lin-1-3', 'SC-Unit-1-lin-1-5-lin-1-4', 
        'SC-Unit-1-lin-1-5-lin-1-5', 'SC-Unit-1-lin-2-1-lin-1-2', 
        'SC-Unit-1-lin-2-1-lin-1-3', 'SC-Unit-1-lin-2-1-lin-1-4', 
        'SC-Unit-1-lin-2-1-lin-1-5', 'SC-Unit-1-lin-2-3-lin-1-2', 
        'SC-Unit-1-lin-2-3-lin-1-3', 'SC-Unit-1-lin-2-3-lin-1-4', 
        'SC-Unit-1-lin-2-3-lin-1-5', 'SC-Unit-1-lin-2-5-lin-1-2', 
        'SC-Unit-1-lin-2-5-lin-1-3', 'SC-Unit-1-lin-2-5-lin-1-4', 
        'SC-Unit-1-lin-2-5-lin-1-5', 'SC-Unit-1-lin-4-1-lin-1-2', 
        'SC-Unit-1-lin-4-1-lin-1-3', 'SC-Unit-1-lin-4-1-lin-1-4', 
        'SC-Unit-1-lin-4-1-lin-1-5', 'SC-Unit-1-lin-4-3-lin-1-2', 
        'SC-Unit-1-lin-4-3-lin-1-3', 'SC-Unit-1-lin-4-3-lin-1-4', 
        'SC-Unit-1-lin-4-3-lin-1-5', 'SC-Unit-1-lin-4-5-lin-1-2', 
        'SC-Unit-1-lin-4-5-lin-1-3', 'SC-Unit-1-lin-4-5-lin-1-4', 
        'SC-Unit-1-lin-4-5-lin-1-5', 'SC-Unit-1-lin-3-1-lin-1-2', 
        'SC-Unit-1-lin-3-1-lin-1-3', 'SC-Unit-1-lin-3-1-lin-1-4', 
        'SC-Unit-1-lin-3-1-lin-1-5', 'SC-Unit-1-lin-3-3-lin-1-2', 
        'SC-Unit-1-lin-3-3-lin-1-3', 'SC-Unit-1-lin-3-3-lin-1-4', 
        'SC-Unit-1-lin-3-3-lin-1-5', 'SC-Unit-1-lin-3-5-lin-1-2', 
        'SC-Unit-1-lin-3-5-lin-1-3', 'SC-Unit-1-lin-3-5-lin-1-4', 
        'SC-Unit-1-lin-3-5-lin-1-5', 'SC-Unit-1-lin-5-1-lin-1-2', 
        'SC-Unit-1-lin-5-1-lin-1-3', 'SC-Unit-1-lin-5-1-lin-1-4', 
        'SC-Unit-1-lin-5-1-lin-1-5', 'SC-Unit-1-lin-5-3-lin-1-2', 
        'SC-Unit-1-lin-5-3-lin-1-3', 'SC-Unit-1-lin-5-3-lin-1-4', 
        'SC-Unit-1-lin-5-3-lin-1-5', 'SC-Unit-1-lin-5-5-lin-1-2', 
        'SC-Unit-1-lin-5-5-lin-1-3', 'SC-Unit-1-lin-5-5-lin-1-4', 
        'SC-Unit-1-lin-5-5-lin-1-5'), vector=(-8.0, 0.0, -8.0))
    mdb.models[model_name].rootAssembly.translate(instanceList=('Moving_Die-1', ), 
        vector=(0.0, 16.0, 0.0))
    mdb.models[model_name].rootAssembly.InstanceFromBooleanMerge(domain=GEOMETRY, 
        instances=(mdb.models[model_name].rootAssembly.instances['SC-Unit-1'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-1-2'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-1-3'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-1-4'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-1-5'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-2-1'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-2-2'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-2-3'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-2-4'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-2-5'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-3-1'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-3-2'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-3-3'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-3-4'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-3-5'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-4-1'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-4-2'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-4-3'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-4-4'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-4-5'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-5-1'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-5-2'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-5-3'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-5-4'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-5-5'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-1-2-1'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-1-3-1'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-1-4-1'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-1-5-1'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-1-2-lin-1-2'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-1-2-lin-1-3'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-1-2-lin-1-4'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-1-2-lin-1-5'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-1-4-lin-1-2'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-1-4-lin-1-3'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-1-4-lin-1-4'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-1-4-lin-1-5'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-2-2-lin-1-2'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-2-2-lin-1-3'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-2-2-lin-1-4'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-2-2-lin-1-5'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-2-4-lin-1-2'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-2-4-lin-1-3'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-2-4-lin-1-4'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-2-4-lin-1-5'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-3-2-lin-1-2'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-3-2-lin-1-3'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-3-2-lin-1-4'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-3-2-lin-1-5'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-4-2-lin-1-2'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-4-2-lin-1-3'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-4-2-lin-1-4'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-4-2-lin-1-5'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-4-4-lin-1-2'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-4-4-lin-1-3'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-4-4-lin-1-4'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-4-4-lin-1-5'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-3-4-lin-1-2'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-3-4-lin-1-3'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-3-4-lin-1-4'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-3-4-lin-1-5'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-5-2-lin-1-2'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-5-2-lin-1-3'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-5-2-lin-1-4'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-5-2-lin-1-5'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-5-4-lin-1-2'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-5-4-lin-1-3'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-5-4-lin-1-4'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-5-4-lin-1-5'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-1-3-lin-1-2'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-1-3-lin-1-3'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-1-3-lin-1-4'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-1-3-lin-1-5'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-1-5-lin-1-2'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-1-5-lin-1-3'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-1-5-lin-1-4'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-1-5-lin-1-5'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-2-1-lin-1-2'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-2-1-lin-1-3'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-2-1-lin-1-4'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-2-1-lin-1-5'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-2-3-lin-1-2'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-2-3-lin-1-3'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-2-3-lin-1-4'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-2-3-lin-1-5'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-2-5-lin-1-2'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-2-5-lin-1-3'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-2-5-lin-1-4'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-2-5-lin-1-5'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-4-1-lin-1-2'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-4-1-lin-1-3'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-4-1-lin-1-4'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-4-1-lin-1-5'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-4-3-lin-1-2'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-4-3-lin-1-3'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-4-3-lin-1-4'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-4-3-lin-1-5'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-4-5-lin-1-2'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-4-5-lin-1-3'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-4-5-lin-1-4'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-4-5-lin-1-5'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-3-1-lin-1-2'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-3-1-lin-1-3'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-3-1-lin-1-4'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-3-1-lin-1-5'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-3-3-lin-1-2'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-3-3-lin-1-3'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-3-3-lin-1-4'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-3-3-lin-1-5'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-3-5-lin-1-2'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-3-5-lin-1-3'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-3-5-lin-1-4'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-3-5-lin-1-5'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-5-1-lin-1-2'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-5-1-lin-1-3'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-5-1-lin-1-4'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-5-1-lin-1-5'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-5-3-lin-1-2'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-5-3-lin-1-3'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-5-3-lin-1-4'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-5-3-lin-1-5'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-5-5-lin-1-2'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-5-5-lin-1-3'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-5-5-lin-1-4'], 
        mdb.models[model_name].rootAssembly.instances['SC-Unit-1-lin-5-5-lin-1-5']), 
        name='SC-Structure', originalInstances=SUPPRESS)


   # step
    mdb.models[model_name].StaticStep(initialInc=0.01, maxInc=0.1, maxNumInc=1000000
        , minInc=1e-09, name='Step-StG', nlgeom=ON, previous='Initial')
    mdb.models[model_name].fieldOutputRequests['F-Output-1'].setValues(variables=(
        'S', 'PE', 'PEEQ', 'PEMAG', 'LE', 'U', 'RF', 'CF'))
    mdb.models[model_name].rootAssembly.Set(name='moving-rp', referencePoints=(
        mdb.models[model_name].rootAssembly.instances['Moving_Die-1'].referencePoints[2], 
        ))
    mdb.models[model_name].rootAssembly.Set(name='fixed-rp', referencePoints=(
        mdb.models[model_name].rootAssembly.instances['Fixed_Die-1'].referencePoints[2], 
        ))
    mdb.models[model_name].historyOutputRequests['H-Output-1'].setValues(rebar=
        EXCLUDE, region=mdb.models[model_name].rootAssembly.sets['moving-rp'], 
        sectionPoints=DEFAULT, variables=('U2', 'RF2', 'ALLAE', 'ALLCD', 'ALLDMD', 
        'ALLEE', 'ALLFD', 'ALLIE', 'ALLJD', 'ALLKE', 'ALLKL', 'ALLPD', 'ALLQB', 
        'ALLSE', 'ALLSD', 'ALLVD', 'ALLWK', 'ETOTAL'))

        # interaction
    
    mdb.models[model_name].ContactProperty('IntProp-1')
    mdb.models[model_name].interactionProperties['IntProp-1'].TangentialBehavior(
        dependencies=0, directionality=ISOTROPIC, elasticSlipStiffness=None, 
        formulation=PENALTY, fraction=0.005, maximumElasticSlip=FRACTION, 
        pressureDependency=OFF, shearStressLimit=None, slipRateDependency=OFF, 
        table=((0.3, ), ), temperatureDependency=OFF)
    mdb.models[model_name].interactionProperties['IntProp-1'].NormalBehavior(
        allowSeparation=ON, constraintEnforcementMethod=DEFAULT, 
        pressureOverclosure=HARD)
    mdb.models[model_name].rootAssembly.Surface(name='CP-1-Fixed_Die-1', side1Faces=
        mdb.models[model_name].rootAssembly.instances['Fixed_Die-1'].faces.getSequenceFromMask(
        ('[#1 ]', ), ))
    mdb.models[model_name].rootAssembly.Surface(name='CP-1-SC-Structure-1', 
        side1Faces=
        mdb.models[model_name].rootAssembly.instances['SC-Structure-1'].faces.getSequenceFromMask(
        ('[#0:16 #80000 ]', ), ))
    mdb.models[model_name].rootAssembly.Surface(name='CP-2-Moving_Die-1', 
        side2Faces=
        mdb.models[model_name].rootAssembly.instances['Moving_Die-1'].faces.getSequenceFromMask(
        ('[#1 ]', ), ))
    mdb.models[model_name].rootAssembly.Surface(name='CP-2-SC-Structure-1', 
        side1Faces=
        mdb.models[model_name].rootAssembly.instances['SC-Structure-1'].faces.getSequenceFromMask(
        ('[#0:5 #40000000 ]', ), ))
    mdb.models[model_name].SurfaceToSurfaceContactStd(adjustMethod=NONE, 
        contactControls='', createStepName='Initial', enforcement=
        SURFACE_TO_SURFACE, interactionProperty='IntProp-1', master=
        mdb.models[model_name].rootAssembly.surfaces['CP-1-Fixed_Die-1'], name=
        'CP-1-Fixed_Die-1-SC-Structure-1', slave=
        mdb.models[model_name].rootAssembly.surfaces['CP-1-SC-Structure-1'], 
        sliding=FINITE, surfaceSmoothing=AUTOMATIC)
    mdb.models[model_name].SurfaceToSurfaceContactStd(adjustMethod=NONE, 
        contactControls='', createStepName='Initial', enforcement=
        SURFACE_TO_SURFACE, interactionProperty='IntProp-1', master=
        mdb.models[model_name].rootAssembly.surfaces['CP-2-Moving_Die-1'], name=
        'CP-2-Moving_Die-1-SC-Structure-1', slave=
        mdb.models[model_name].rootAssembly.surfaces['CP-2-SC-Structure-1'], 
        sliding=FINITE, surfaceSmoothing=AUTOMATIC)

    #     # load
    
    mdb.models[model_name].EncastreBC(createStepName='Initial', localCsys=None, 
        name='Fix-Plate', region=
        mdb.models[model_name].rootAssembly.sets['fixed-rp'])
    mdb.models[model_name].VelocityBC(amplitude=UNSET, createStepName='Step-StG', 
    distributionType=UNIFORM, fieldName='', localCsys=None, name='Moving-Plate'
    , region=mdb.models[model_name].rootAssembly.sets['moving-rp'], v1=0.0, v2=
    -0.015, v3=0.0, vr1=0.0, vr2=0.0, vr3=0.0)

    #     # mesh

    mdb.models[model_name].parts['SC-Structure'].setMeshControls(elemShape=TET, 
        regions=
        mdb.models[model_name].parts['SC-Structure'].cells.getSequenceFromMask((
        '[#1 ]', ), ), technique=FREE)
    mdb.models[model_name].parts['SC-Structure'].setElementType(elemTypes=(ElemType(
        elemCode=C3D20R, elemLibrary=STANDARD), ElemType(elemCode=C3D15, 
        elemLibrary=STANDARD), ElemType(elemCode=C3D10, elemLibrary=STANDARD)), 
        regions=(
        mdb.models[model_name].parts['SC-Structure'].cells.getSequenceFromMask((
        '[#1 ]', ), ), ))
    mdb.models[model_name].parts['SC-Structure'].setElementType(elemTypes=(ElemType(
        elemCode=C3D20R, elemLibrary=STANDARD), ElemType(elemCode=C3D15, 
        elemLibrary=STANDARD), ElemType(elemCode=C3D10, elemLibrary=STANDARD, 
        secondOrderAccuracy=OFF, distortionControl=DEFAULT)), regions=(
        mdb.models[model_name].parts['SC-Structure'].cells.getSequenceFromMask((
        '[#1 ]', ), ), ))
    mdb.models[model_name].parts['SC-Structure'].seedPart(deviationFactor=0.1, 
        minSizeFactor=0.1, size=0.4)
    mdb.models[model_name].parts['SC-Structure'].generateMesh()
   # jobs
    mdb.models[model_name].rootAssembly.regenerate()
    mdb.Job(atTime=None, contactPrint=OFF, description='', echoPrint=OFF, 
        explicitPrecision=SINGLE, getMemoryFromAnalysis=True, historyPrint=OFF, 
        memory=90, memoryUnits=PERCENTAGE, model=model_name, modelPrint=OFF, 
        multiprocessingMode=DEFAULT, name='Job-model'+str(k), nodalOutputPrecision=SINGLE, 
        numCpus=6, numDomains=6, numGPUs=0, queue=None, resultsFormat=ODB, scratch=
        '', type=ANALYSIS, userSubroutine='', waitHours=0, waitMinutes=0)

