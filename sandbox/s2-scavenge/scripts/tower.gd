extends StaticBody3D
## The build site, which is also the thing being built: a half-clad tower with a
## missing head (D66, D72). The skeleton already stands — what is absent is the
## light, and what you deliver is the cladding and the head that carries it.
##
## The slots announce themselves as faintly glowing outlines in the shape of the
## part that fits them, which is D56 without a prompt or an icon.

signal delivered(done: int, total: int)
signal lit

const SLOT_NAMES := ["Slot1", "Slot2", "Slot3", "Slot4", "Slot5", "SlotHead"]
const HEAD_SLOT := "SlotHead"

## Slot name -> the name of the part that went into it. That is the whole save
## state of the tower (D67).
var filled := {}


func _ready() -> void:
	for slot_name in SLOT_NAMES:
		var slot := get_node(slot_name) as Node3D
		if slot_name in filled:
			slot.get_node("Ghost").hide()


func total() -> int:
	return SLOT_NAMES.size()


func done() -> int:
	return filled.size()


func is_complete() -> bool:
	return filled.size() == SLOT_NAMES.size()


func is_lit() -> bool:
	return is_complete()


## The first slot that will take this part, or null if every one it fits is full.
## Heavy assemblies go to the head and only the head; everything else clads.
func slot_for(part: Node3D) -> Node3D:
	if part.get("needs_machine") == true:
		return null if HEAD_SLOT in filled else get_node(HEAD_SLOT) as Node3D

	for slot_name in SLOT_NAMES:
		if slot_name == HEAD_SLOT:
			continue
		if not (slot_name in filled):
			return get_node(slot_name) as Node3D

	return null


func can_take(part: Node3D) -> bool:
	return slot_for(part) != null


func deliver(part: Node3D) -> bool:
	var slot := slot_for(part)
	if slot == null:
		return false

	_fill(slot, part)
	return true


## Read the tower back from a save. Parts are looked up by name in the world,
## which is where they start, and moved to the slot they had reached.
func restore(saved: Dictionary, world: Node) -> void:
	for slot_name in saved:
		var slot := get_node_or_null(NodePath(str(slot_name))) as Node3D
		var part := world.get_node_or_null(NodePath(str(saved[slot_name]))) as Node3D
		if slot != null and part != null:
			_fill(slot, part)


func _fill(slot: Node3D, part: Node3D) -> void:
	slot.get_node("Ghost").hide()
	part.lock()
	part.take(slot)
	filled[String(slot.name)] = String(part.name)

	delivered.emit(filled.size(), total())

	if is_complete():
		_light_up()


func _light_up() -> void:
	# The occupied slot also holds its own ghost, so ask which child can light up
	# rather than trusting an index.
	for child in get_node(HEAD_SLOT).get_children():
		if child.has_method("power_on"):
			child.call("power_on")
			break

	lit.emit()
