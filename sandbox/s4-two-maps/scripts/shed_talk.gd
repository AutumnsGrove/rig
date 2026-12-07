extends Node

## The shed conversation, authored as a beat rather than a queue: which line,
## and how long after the previous one started.
##
## The cut is a timing decision and lives here. D83 asks for lines that
## interrupt each other, so `shed-04` starts while Amanda is mid-sentence and
## stops her; nothing in the dialogue node assumes a strict order.
##
## Line durations, from the manifest on 2026-12-07: 1.58, 3.47, 5.02, 1.48,
## 1.68 seconds. The waits below are tuned against those, not guessed.

@export var dialogue_path: NodePath

var _played := false
var _dialogue: Variant


func _ready() -> void:
	_dialogue = get_node_or_null(dialogue_path)


func play() -> bool:
	if _played or _dialogue == null:
		return false
	_played = true
	_run()
	return true


func _run() -> void:
	_dialogue.say("shed-01")
	await _wait(2.2)
	_dialogue.say("shed-02")
	await _wait(4.0)
	_dialogue.say("shed-03")
	await _wait(2.4)  # she is mid-sentence, not finished
	_dialogue.say("shed-04", true)
	await _wait(2.4)
	_dialogue.say("shed-05")
	await _wait(2.4)
	_dialogue.stop()


func _wait(seconds: float) -> void:
	await get_tree().create_timer(seconds).timeout
