extends Node3D
## Two identical rooms, one built from generated textures and one from a
## hand-made CC0 pack, lit and framed the same way so the only difference is the
## material. This is the comparison, in 3D, because materials are judged at
## distance and not at 1:1.

const TEXELS_PER_METRE := 16.0

## Room 1: our palette, our generator. Room 2: Screaming Brain Studios' Tiny
## Texture Pack 2 (CC0, 128 px, synthesised from public-domain photographs).
const ROOMS := [
	{
		"label": "generated · dusk-salvage",
		"at": -4.6,
		"wall": "res://room/textures/generated/concrete.png",
		"floor": "res://room/textures/generated/floor-plate.png",
		"crate": "res://room/textures/generated/hull.png",
		"sheet": "res://room/textures/generated/tarp.png",
	},
	{
		"label": "pack · CC0, hand-made",
		"at": 4.6,
		"wall": "res://room/textures/pack/stone.png",
		"floor": "res://room/textures/pack/metal.png",
		"crate": "res://room/textures/pack/wood.png",
		"sheet": "res://room/textures/pack/plaster.png",
	},
]


func _ready() -> void:
	_ready_camera()
	for room in ROOMS:
		_build(room)


func _build(room: Dictionary) -> void:
	var root := Node3D.new()
	root.position.x = room["at"]
	add_child(root)

	# Floor, three walls, a crate and a hanging sheet: enough to see a material
	# on a horizontal, a vertical, a small object and something soft.
	_box(root, Vector3(6, 0.2, 6), Vector3(0, -0.1, 0), room["floor"])
	_box(root, Vector3(6, 3, 0.2), Vector3(0, 1.5, -3), room["wall"])
	_box(root, Vector3(0.2, 3, 6), Vector3(-3, 1.5, 0), room["wall"])
	_box(root, Vector3(0.2, 3, 6), Vector3(3, 1.5, 0), room["wall"])

	_box(root, Vector3(0.9, 0.9, 0.9), Vector3(-1.6, 0.45, -1.9), room["crate"])
	_box(root, Vector3(1.2, 0.7, 0.9), Vector3(1.4, 0.35, -1.6), room["crate"])

	_sheet(root, room["sheet"])

	var label := Label3D.new()
	label.text = room["label"]
	label.position = Vector3(0, 3.4, 0)
	label.font_size = 96
	label.pixel_size = 0.004
	label.modulate = Color(0.85, 0.79, 0.65)
	label.billboard = BaseMaterial3D.BILLBOARD_ENABLED
	label.no_depth_test = true
	root.add_child(label)


func _ready_camera() -> void:
	var camera := get_node_or_null("Camera") as Camera3D
	if camera != null:
		camera.look_at(Vector3(0, 1.15, 0))


func _material(path: String) -> StandardMaterial3D:
	var texture := load(path) as Texture2D
	if texture == null:
		push_error("no texture at %s — run: godot --headless --import --path ." % path)
		return StandardMaterial3D.new()

	var material := StandardMaterial3D.new()
	material.albedo_texture = texture
	material.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST_WITH_MIPMAPS
	material.roughness = 0.95
	material.metallic = 0.0

	# One texel density for both sets, so neither wins by accident: a 64 px
	# texture covers four metres, a 128 px one covers eight.
	var metres_per_tile := texture.get_width() / TEXELS_PER_METRE
	material.uv1_scale = Vector3(1.0 / metres_per_tile, 1.0 / metres_per_tile, 1.0)
	return material


func _box(parent: Node3D, size: Vector3, at: Vector3, texture: String) -> void:
	var mesh := MeshInstance3D.new()
	var box := BoxMesh.new()
	box.size = size
	mesh.mesh = box
	mesh.material_override = _material(texture)
	mesh.position = at
	parent.add_child(mesh)


func _sheet(parent: Node3D, texture: String) -> void:
	"""A tarp hanging from the ceiling, for something soft and folded."""
	var mesh := MeshInstance3D.new()
	var plane := PlaneMesh.new()
	plane.size = Vector2(2.4, 2.2)
	mesh.mesh = plane
	mesh.material_override = _material(texture)
	mesh.position = Vector3(-2.4, 1.6, 1.2)
	mesh.rotation.y = deg_to_rad(76)
	mesh.rotation.z = deg_to_rad(3)
	parent.add_child(mesh)
