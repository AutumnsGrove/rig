extends "res://scripts/part.gd"
## The one piece of salvage that is a whole assembly rather than a part: the
## tower's head, with the lamp on it. It is the only thing Seth is needed for
## (D72), and it is what the tower is waiting for.
##
## The lamp is carried dark and switched on by whoever the tower belongs to,
## so this scene owns how "lit" looks and the tower owns when.

@onready var _lens: MeshInstance3D = $Lamp/Lens
@onready var _light: OmniLight3D = $Lamp/Light
@onready var _shaft: MeshInstance3D = $Lamp/Shaft


func power_on() -> void:
	var lens := _lens.mesh.surface_get_material(0) as StandardMaterial3D
	if lens != null:
		var lit := lens.duplicate() as StandardMaterial3D
		lit.emission = Color(1.0, 0.78, 0.45, 1.0)
		lit.emission_energy_multiplier = 4.0
		_lens.material_override = lit

	_shaft.show()

	# It comes on rather than appears on, which is what the dusk is for (D69).
	create_tween().tween_property(_light, "light_energy", 3.2, 1.4)
