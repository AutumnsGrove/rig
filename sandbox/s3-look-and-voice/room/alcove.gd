extends Node3D
## One small room, built three ways: from designed 32 px materials, from a
## hand-made CC0 pack, and from materials forged on the mini. Same geometry, same
## lamp, same camera, so the only difference is the surface.
##
## ALCOVE=pixel|pack|forged selects the set. The room is deliberately furnished —
## bench, crate, barrel, tarp, a doorway, and a post the height of a person —
## because a material in an empty box tells you nothing about whether a place is
## worth standing in.

const TEXTURE_METRES := {
	"pixel": 1.0,   # 32 px over 1 m: one pixel is 3 cm, one brick 50 x 25 cm
	"pack": 4.0,    # 128 px over 4 m
	"forged": 2.0,  # 64 px over 2 m: a pixel is 3 cm, the way the PS1 packs do it
	"forged-quiet": 2.0,
}

const SETS := {
	"pixel": {
		"floor": "res://room/textures/pixel/planks.png",
		"wall": "res://room/textures/pixel/brick.png",
		"side": "res://room/textures/pixel/panel.png",
		"crate": "res://room/textures/pixel/crate.png",
		"cloth": "res://room/textures/pixel/canvas.png",
	},
	"pack": {
		"floor": "res://room/textures/pack/metal.png",
		"wall": "res://room/textures/pack/stone.png",
		"side": "res://room/textures/pack/plaster.png",
		"crate": "res://room/textures/pack/wood.png",
		"cloth": "res://room/textures/pack/plaster.png",
	},
	# The seed is in the filename on purpose: the path is the provenance.
	"forged": {
		"floor": "res://room/textures/forged/ground-1107.png",
		"wall": "res://room/textures/forged/stone-1101.png",
		"side": "res://room/textures/forged/plaster-1102.png",
		"crate": "res://room/textures/forged/planks-1103.png",
		"cloth": "res://room/textures/forged/canvas-1106.png",
	},
	# Same sources, calmer crush: four steps instead of five, a fifth of the dither.
	"forged-quiet": {
		"floor": "res://room/textures/forged-quiet/ground-1107.png",
		"wall": "res://room/textures/forged-quiet/stone-1101.png",
		"side": "res://room/textures/forged-quiet/plaster-1102.png",
		"crate": "res://room/textures/forged-quiet/planks-1103.png",
		"cloth": "res://room/textures/forged-quiet/canvas-1106.png",
	},
}

var style := "pixel"


func _ready() -> void:
	style = OS.get_environment("ALCOVE")
	if not SETS.has(style):
		style = "pixel"

	var tex: Dictionary = SETS[style]
	_build(tex)
	_frame()


func _build(tex: Dictionary) -> void:
	# Shell: floor, ceiling, three walls, with a doorway in the back one.
	_box(Vector3(4.4, 0.2, 4.4), Vector3(0, -0.1, 0), tex["floor"])
	_box(Vector3(4.4, 0.2, 4.4), Vector3(0, 3.1, 0), tex["side"])

	_box(Vector3(0.24, 3, 4.4), Vector3(-2.2, 1.5, 0), tex["side"])
	_box(Vector3(0.24, 3, 4.4), Vector3(2.2, 1.5, 0), tex["side"])

	# Back wall in three pieces, leaving a door 1.1 m wide and 2.1 m tall.
	_box(Vector3(1.4, 3, 0.24), Vector3(-1.62, 1.5, -2.2), tex["wall"])
	_box(Vector3(1.4, 3, 0.24), Vector3(1.62, 1.5, -2.2), tex["wall"])
	_box(Vector3(1.85, 0.9, 0.24), Vector3(0, 2.55, -2.2), tex["wall"])

	# A dark corridor beyond the door, so the opening reads as going somewhere.
	_box(Vector3(1.1, 2.1, 2.4), Vector3(0, 1.05, -3.5), tex["side"])
	var corridor := OmniLight3D.new()
	corridor.position = Vector3(0, 1.6, -3.2)
	corridor.light_color = Color(1, 0.72, 0.42)
	corridor.light_energy = 0.8
	corridor.omni_range = 5.0
	add_child(corridor)

	# Furniture. A bench at hip height, a crate, a barrel.
	_box(Vector3(1.8, 0.1, 0.6), Vector3(-1.1, 0.92, -1.75), tex["crate"])
	for x in [-1.9, -0.3]:
		for z in [-2.0, -1.5]:
			_box(Vector3(0.1, 0.9, 0.1), Vector3(x, 0.45, z), tex["side"])

	_box(Vector3(0.7, 0.7, 0.7), Vector3(1.35, 0.35, -1.7), tex["crate"])

	var barrel := MeshInstance3D.new()
	var cylinder := CylinderMesh.new()
	cylinder.top_radius = 0.29
	cylinder.bottom_radius = 0.29
	cylinder.height = 0.9
	cylinder.radial_segments = 12
	barrel.mesh = cylinder
	barrel.material_override = _material(tex["crate"])
	barrel.position = Vector3(1.5, 0.45, -0.6)
	add_child(barrel)

	# A tarp half over the bench, and one hanging on the side wall.
	_sheet(Vector3(-1.1, 0.99, -1.7), Vector2(1.6, 1.1), -90.0, tex["cloth"])
	_sheet(Vector3(2.05, 1.5, 0.7), Vector2(1.6, 2.0), 90.0, tex["cloth"])

	# The lamp: a small hot box on the back wall, and the light it throws.
	var housing := MeshInstance3D.new()
	var shell := BoxMesh.new()
	shell.size = Vector3(0.34, 0.18, 0.18)
	housing.mesh = shell
	var shell_mat := StandardMaterial3D.new()
	shell_mat.albedo_color = Color(0.12, 0.12, 0.14)
	shell_mat.metallic = 0.4
	shell_mat.roughness = 0.6
	housing.material_override = shell_mat
	housing.position = Vector3(0.55, 2.45, -2.05)
	add_child(housing)

	var hot := MeshInstance3D.new()
	var pane := BoxMesh.new()
	pane.size = Vector3(0.28, 0.03, 0.14)
	hot.mesh = pane
	var hot_mat := StandardMaterial3D.new()
	hot_mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	hot_mat.albedo_color = Color(1.0, 0.92, 0.78)
	hot_mat.emission_enabled = true
	hot_mat.emission = Color(1.0, 0.85, 0.6)
	hot_mat.emission_energy_multiplier = 3.0
	hot.material_override = hot_mat
	hot.position = Vector3(0.55, 2.35, -2.06)
	add_child(hot)
	var lamp := OmniLight3D.new()
	lamp.position = Vector3(0.55, 2.35, -1.95)
	lamp.light_color = Color(1, 0.91, 0.78)
	lamp.light_energy = 1.5
	lamp.omni_range = 7.5
	lamp.shadow_enabled = true
	add_child(lamp)

	# A dim cool fill from behind the camera: without it the warm lamp owns
	# every surface and gold is the only colour you can judge.
	var fill := OmniLight3D.new()
	fill.position = Vector3(-0.4, 2.2, 2.6)
	fill.light_color = Color(0.62, 0.74, 0.95)
	fill.light_energy = 0.5
	fill.omni_range = 8.0
	add_child(fill)

	# A person's height, for scale. Nobody is going to mistake this for a model.
	var post := MeshInstance3D.new()
	var box := BoxMesh.new()
	box.size = Vector3(0.22, 1.7, 0.22)
	post.mesh = box
	post.position = Vector3(-0.15, 0.85, 0.9)
	var post_mat := StandardMaterial3D.new()
	post_mat.albedo_color = Color(0.88, 0.62, 0.26)
	post_mat.roughness = 0.85
	post.material_override = post_mat
	add_child(post)


func _frame() -> void:
	var camera := get_node_or_null("Camera") as Camera3D
	if camera != null:
		camera.look_at(Vector3(0.1, 1.05, -1.8))


func _material(path: String) -> StandardMaterial3D:
	var material := StandardMaterial3D.new()
	var texture := load(path) as Texture2D
	if texture == null:
		push_error("no texture at %s — run godot --headless --import --path ." % path)
		return material

	material.albedo_texture = texture
	material.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST_WITH_MIPMAPS
	material.roughness = 0.92
	material.metallic = 0.0

	var metres: float = TEXTURE_METRES[style]
	material.uv1_scale = Vector3(1.0 / metres, 1.0 / metres, 1.0)
	return material


func _box(size: Vector3, at: Vector3, texture: String, emissive := false) -> void:
	var mesh := MeshInstance3D.new()
	var box := BoxMesh.new()
	box.size = size
	mesh.mesh = box

	if emissive:
		var material := StandardMaterial3D.new()
		material.albedo_color = Color(1, 0.86, 0.6)
		material.emission_enabled = true
		material.emission = Color(1, 0.76, 0.45)
		material.emission_energy_multiplier = 4.0
		mesh.material_override = material
	else:
		mesh.material_override = _material(texture)

	mesh.position = at
	add_child(mesh)


func _sheet(at: Vector3, size: Vector2, yaw: float, texture: String) -> void:
	var mesh := MeshInstance3D.new()
	var plane := PlaneMesh.new()
	plane.size = size
	mesh.mesh = plane
	mesh.material_override = _material(texture)
	mesh.position = at
	mesh.rotation_degrees = Vector3(90, yaw, 0)
	add_child(mesh)
