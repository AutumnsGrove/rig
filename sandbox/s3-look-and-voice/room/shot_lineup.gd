extends SceneTree
## A material lineup, built to answer one question: at the distance the game is
## actually played from, can you tell what a surface is?
##
##   LINEUP=forged-quiet SAVE=/tmp/lineup.png \
##     godot --path . --script res://room/shot_lineup.gd --quit-after 600
##
## Every texture in the named folder becomes a panel, once per distance band, with
## its name over it. Same light, same camera height as the game (D64: about 10 m
## back and 4 m up), so the only variables are the material and how far away it
## is. The alcove answered "is this a room"; this answers "can I read it".

const SETS := {
	"pixel": "res://room/textures/pixel",
	"pack": "res://room/textures/pack",
	"retinted": "res://room/textures/retinted",
	"forged": "res://room/textures/forged",
	"forged-quiet": "res://room/textures/forged-quiet",
}

const BANDS := [0.0, -5.0, -11.0]  # each material recedes through these
const PANEL := Vector3(1.0, 1.3, 0.28)
const SPACING := 1.34
const METRES := 2.0  # one tile covers two metres, so a pixel is about 3 cm

var style := "forged"
var stage: Node3D


func _initialize() -> void:
	_run.call_deferred()


func _run() -> void:
	style = OS.get_environment("LINEUP")
	if not SETS.has(style):
		style = "forged"

	var folder := SETS[style] as String
	var files := _textures(folder)
	if files.is_empty():
		push_error("no textures in %s — run godot --headless --path . --import" % folder)
		quit(1)
		return

	stage = Node3D.new()
	root.add_child(stage)

	_light()
	_ground(files)
	_panels(files)
	_scale_marks()

	for _i in 30:
		await physics_frame
	await RenderingServer.frame_post_draw

	var path := OS.get_environment("SAVE")
	if path.is_empty():
		path = "/tmp/lineup.png"
	root.get_texture().get_image().save_png(path)
	print("saved %s  (%s, %d materials)" % [path, style, files.size()])
	quit()


func _textures(folder: String) -> Array[String]:
	var names: Array[String] = []
	var dir := DirAccess.open(folder)
	if dir == null:
		return names
	for file in dir.get_files():
		if file.ends_with(".png") and not file.ends_with("-x3.png"):
			names.append(folder + "/" + file)
	names.sort()
	return names


func _light() -> void:
	var env := Environment.new()
	env.background_mode = Environment.BG_COLOR
	env.background_color = Color(0.055, 0.07, 0.10)
	env.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	env.ambient_light_color = Color(0.34, 0.42, 0.56)
	env.ambient_light_energy = 0.62
	env.fog_enabled = true
	env.fog_light_color = Color(0.10, 0.12, 0.17)
	env.fog_density = 0.012
	var world := WorldEnvironment.new()
	world.environment = env
	stage.add_child(world)

	# Dusk key: low, warm, from behind the camera's left shoulder.
	var key := DirectionalLight3D.new()
	key.light_color = Color(1.0, 0.86, 0.70)
	key.light_energy = 1.15
	key.shadow_enabled = true
	stage.add_child(key)
	key.position = Vector3(9, 11, 10)
	key.look_at(Vector3(0, 1, -4))

	var camera := Camera3D.new()
	camera.position = Vector3(0, 3.4, 6)
	camera.fov = 64
	camera.near = 0.05
	camera.far = 120
	stage.add_child(camera)
	camera.look_at(Vector3(0, 0.95, -6.0))


func _ground(files: Array[String]) -> void:
	var mesh := MeshInstance3D.new()
	var plane := PlaneMesh.new()
	plane.size = Vector2(34, 40)
	mesh.mesh = plane
	mesh.position = Vector3(0, 0, -5)
	var chosen := ""
	for path in files:
		if path.get_file().begins_with("ground"):
			chosen = path
	if chosen.is_empty() and not files.is_empty():
		chosen = files[0]
	mesh.material_override = _material(chosen, 3.0)
	stage.add_child(mesh)


func _panels(files: Array[String]) -> void:
	# Each material is its own row going away from the camera, so the near, middle
	# and far panel of one surface sit in a line and the eye can follow the change.
	var width := SPACING * float(files.size() - 1)
	var x := -width * 0.5
	for path in files:
		for band in BANDS:
			var panel := MeshInstance3D.new()
			var box := BoxMesh.new()
			box.size = PANEL
			panel.mesh = box
			panel.position = Vector3(x, PANEL.y * 0.5, band)
			panel.material_override = _material(path, METRES)
			stage.add_child(panel)

		var label := Label3D.new()
		label.text = path.get_file().get_basename().split("-")[0]
		label.position = Vector3(x, PANEL.y + 0.14, BANDS[0])
		label.billboard = BaseMaterial3D.BILLBOARD_ENABLED
		label.pixel_size = 0.0035
		label.font_size = 40
		label.modulate = Color(0.90, 0.91, 0.94)
		label.outline_size = 8
		label.outline_modulate = Color(0.03, 0.04, 0.06)
		stage.add_child(label)
		x += SPACING


func _scale_marks() -> void:
	# A person, and something the size of the rig, so the panels have a scale.
	var post := MeshInstance3D.new()
	var bar := BoxMesh.new()
	bar.size = Vector3(0.22, 1.7, 0.22)
	post.mesh = bar
	post.position = Vector3(-7.4, 0.85, 1.4)
	post.material_override = _flat(Color(0.86, 0.60, 0.26))
	stage.add_child(post)

	var rig := MeshInstance3D.new()
	var hull := BoxMesh.new()
	hull.size = Vector3(1.5, 2.4, 1.1)
	rig.mesh = hull
	rig.position = Vector3(7.6, 1.2, 0.2)
	rig.material_override = _flat(Color(0.30, 0.36, 0.42))
	stage.add_child(rig)


func _material(path: String, metres: float) -> StandardMaterial3D:
	var material := StandardMaterial3D.new()
	var texture := load(path) as Texture2D
	if texture == null:
		push_error("no texture at %s — run godot --headless --path . --import" % path)
		return material
	material.albedo_texture = texture
	material.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST_WITH_MIPMAPS
	material.roughness = 0.92
	material.metallic = 0.0
	material.uv1_scale = Vector3(1.0 / metres, 1.0 / metres, 1.0)
	return material


func _flat(colour: Color) -> StandardMaterial3D:
	var material := StandardMaterial3D.new()
	material.albedo_color = colour
	material.roughness = 0.85
	return material
