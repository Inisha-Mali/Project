import bpy

# =====================================================
# 0 — Delete ONLY previously generated objects
# =====================================================
for obj in list(bpy.data.objects):
    if obj.get("generated_by_script"):
        bpy.data.objects.remove(obj, do_unlink=True)

# =====================================================
# Helper to tag objects
# =====================================================
def mark(obj):
    obj["generated_by_script"] = True

# =====================================================
# 1 — Parameters
# =====================================================
room_length = 14
room_width  = 8

wall_height = 5
wall_thickness = 0.12

frame_count = 5
frame_height = 1.0
frame_width_on_wall = 0.8
frame_thickness = 0.08

half_L = room_length / 2
half_W = room_width / 2
offset = wall_thickness / 2

# =====================================================
# 2 — Floor
# =====================================================
bpy.ops.mesh.primitive_plane_add(size=1, location=(0,0,0))
floor = bpy.context.object
floor.name = "Floor"
floor.dimensions = (room_length, room_width, 0)
mark(floor)

# =====================================================
# 3 — Wall Helper
# =====================================================
def create_wall(location, scale, name):
    bpy.ops.mesh.primitive_cube_add(location=location)
    obj = bpy.context.object
    obj.scale = scale
    obj.name = name
    mark(obj)
    return obj

# =====================================================
# 4 — Walls
# =====================================================
create_wall(
    (half_L - offset, 0, wall_height/2),
    (wall_thickness/2, half_W, wall_height/2),
    "RightWall"
)

create_wall(
    (-half_L + offset, 0, wall_height/2),
    (wall_thickness/2, half_W, wall_height/2),
    "LeftWall"
)

create_wall(
    (0, half_W - offset, wall_height/2),
    (half_L, wall_thickness/2, wall_height/2),
    "BackWall"
)

create_wall(
    (0, -half_W + offset, wall_height/2),
    (half_L, wall_thickness/2, wall_height/2),
    "FrontWall"
)

# =====================================================
# 5 — Frame Placement
# =====================================================
def add_frames_on_right_wall():
    spacing = room_width / (frame_count + 1)
    x_pos = half_L - offset - frame_thickness/2

    for i in range(frame_count):
        y = -half_W + spacing*(i+1)
        bpy.ops.mesh.primitive_cube_add(location=(x_pos, y, 1.5))
        frame = bpy.context.object
        frame.scale = (
            frame_thickness/2,
            frame_width_on_wall/2,
            frame_height/2
        )
        frame.name = f"RightFrame_{i}"
        mark(frame)

def add_frames_on_back_wall():
    spacing = room_length / (frame_count + 1)
    y_pos = half_W - offset - frame_thickness/2

    for i in range(frame_count):
        x = -half_L + spacing*(i+1)
        bpy.ops.mesh.primitive_cube_add(location=(x, y_pos, 1.5))
        frame = bpy.context.object
        frame.scale = (
            frame_width_on_wall/2,
            frame_thickness/2,
            frame_height/2
        )
        frame.name = f"BackFrame_{i}"
        mark(frame)

# =====================================================
# 6 — Create Frames
# =====================================================
add_frames_on_right_wall()
add_frames_on_back_wall()

print("Procedural gallery regenerated safely.")
