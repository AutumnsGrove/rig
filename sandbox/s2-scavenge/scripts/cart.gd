extends CharacterBody3D
## A hand cart. The answer to "one piece at a time is checking boxes": scrap
## goes on the bed, the bed goes to the tower, and the tower takes the lot in
## one go.
##
## It is not a vehicle and it is not honest physics. The cart is dragged toward a
## point behind whoever holds the drawbar, and it lands wherever it lands. That
## is enough to feel like hauling and cheap enough to throw away with the rest of
## the sandbox.
##
## It lives on its own collision layer, which nothing collides with, while still
## colliding with the world itself. The bodies walk through the cart. That is
## deliberate: a cart solid enough to stand on is also a cart that pins the body
## towing it against a wall, and a body pinned inside a cart is a body whose
## spring arm has nowhere to go but into its own head.

@export var capacity: int = 5

## How many pieces Amanda can drag. Past this the cart waits for Seth — which is
## the whole reason there are two bodies (D3, D11).
@export var hand_limit: int = 3

## How far behind the body's centre the drawbar meets it. With the drawbar
## itself that puts the cart about three metres back, which is where a cart
## being pulled actually rides.
@export var hitch_gap: float = 0.9

## Length of the drawbar, centre to tip. The cart swings on this rather than
## sliding to a point behind the body, which is what makes it read as towed.
@export var drawbar_length: float = 2.3
@export var turn_rate: float = 6.0
@export var follow_strength: float = 6.0

## A cap on how fast it can be dragged. Without it, a tow target that jumps —
## a switched body, a loaded save, someone standing on a hill above it — turns
## into a cart flying at a hundred metres a second, through anything in the way.
@export var max_speed: float = 9.0
@export var gravity: float = 18.0

## Height of the bed, and how far each stacked panel sits above the last.
@export var bed_top: float = 0.65
@export var stack_step: float = 0.14

var load: Array[Node3D] = []
var towed_by: Node3D = null


func is_full() -> bool:
	return load.size() >= capacity


func is_empty() -> bool:
	return load.is_empty()


## A machine hauls any load. A person hauls a light one, and has to go and get
## the machine past that.
func can_pull(body: Node3D) -> bool:
	if body == null:
		return false
	if body.get("hauls") == true:
		return true
	return load.size() <= hand_limit


func tow(body: Node3D) -> void:
	towed_by = body


func release() -> void:
	towed_by = null


## Put a piece on the bed. It stops being salvage the way a delivered piece does.
func add(part: Node3D) -> bool:
	if is_full() or part == null:
		return false

	part.lock()
	part.take(self)
	part.position = Vector3(0, bed_top + 0.16 + stack_step * load.size(), 0)
	part.rotation = Vector3.ZERO
	load.append(part)

	# Load it past what a person can drag and a person has to let go — the cart
	# does not slide out from under her, it just stops being hers to move.
	if towed_by != null and not can_pull(towed_by):
		release()

	return true


## Hand the whole load to the tower, one cell at a time, and report how much it
## took. A piece the tower cannot place stays on the cart.
func unload_into(tower: Node3D) -> int:
	var moved := 0

	for part in load.duplicate():
		if not tower.deliver(part):
			break
		load.erase(part)
		moved += 1

	return moved


func state() -> Dictionary:
	var names: Array[String] = []
	for part in load:
		names.append(String(part.name))

	var at := global_position
	return {
		"load": names,
		"at": [at.x, at.y, at.z, rotation.y],
		"towed": towed_by != null,
	}


func restore(saved: Dictionary, world: Node) -> void:
	var pose: Variant = saved.get("at", [])
	if pose is Array and pose.size() == 4:
		global_position = Vector3(pose[0], pose[1], pose[2])
		rotation.y = pose[3]

	for name in saved.get("load", []):
		var part := world.get_node_or_null(NodePath(str(name))) as Node3D
		if part != null:
			add(part)


func _physics_process(delta: float) -> void:
	if is_on_floor():
		velocity.y = 0.0
	else:
		velocity.y -= gravity * delta

	if towed_by == null:
		velocity.x = 0.0
		velocity.z = 0.0
		move_and_slide()
		return

	# The drawbar meets the body here, and the cart swings around it. Chasing a
	# point behind the body instead made the cart lurch sideways every time
	# anyone turned, which is what felt like it was hitching onto her back.
	var hitch := towed_by.global_position + towed_by.global_transform.basis.z * hitch_gap
	hitch.y = global_position.y

	var to_hitch := Vector3(hitch.x - global_position.x, 0.0, hitch.z - global_position.z)
	if to_hitch.length() > 0.2:
		var want := atan2(-to_hitch.x, -to_hitch.z)
		rotation.y = lerp_angle(rotation.y, want, clampf(turn_rate * delta, 0.0, 1.0))

	var forward := -global_transform.basis.z
	var desired := hitch - Vector3(forward.x, 0.0, forward.z) * drawbar_length
	var pull := Vector3(desired.x - global_position.x, 0.0, desired.z - global_position.z) * follow_strength
	pull = pull.limit_length(max_speed)

	velocity.x = pull.x
	velocity.z = pull.z
	move_and_slide()
