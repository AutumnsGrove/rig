extends CanvasLayer

## Dialogue playback from the generated manifest, with subtitles.
##
## D83 says lines can talk over each other, so this is not a queue. Each
## speaker owns a player, `say()` starts a line whenever it is called, and
## `cut_in` stops whoever is talking instead of waiting for them to finish.

signal line_started(id: String)
signal line_cut_short(id: String)

const MANIFEST := "res://manifest.json"

## Which rendering of each voice the game uses. Seth is the machine (D81), and
## it is the same treatment the S3 session settled on, not a new filter.
const VOICE_VARIANT := {"AMANDA": "norm", "SETH": "machine"}

const SPEAKER_COLOUR := {
	"AMANDA": Color(0.937, 0.89, 0.761, 1),
	"SETH": Color(0.604, 0.627, 0.71, 1),
}

## How long the last subtitle stays up after its audio ends.
const HOLD_AFTER_END := 0.35

@onready var amanda: AudioStreamPlayer = $Players/Amanda
@onready var seth: AudioStreamPlayer = $Players/Seth
@onready var subtitles: Control = $Subtitles
@onready var band: ColorRect = $Subtitles/Band
@onready var speaker_label: Label = $Subtitles/Speaker
@onready var line_label: Label = $Subtitles/Line

var lines := {}
var history: Array[String] = []
var cut_short: Array[String] = []
var current_id := ""
var current_file := ""

var _playing_id := {}


func _ready() -> void:
	_load_manifest()
	subtitles.visible = false
	amanda.finished.connect(_on_finished.bind("AMANDA"))
	seth.finished.connect(_on_finished.bind("SETH"))


## Start a line. `cut_in` stops anything still playing, mid-word.
func say(id: String, cut_in := false) -> bool:
	if not lines.has(id):
		push_warning("S4: no line %s in the manifest" % id)
		return false
	if cut_in:
		_cut()

	var entry: Dictionary = lines[id]
	var speaker: String = entry["speaker"]
	var player := _player_for(speaker)
	var file := _file_for(entry)
	if player == null or file.is_empty():
		push_warning("S4: no audio for %s" % id)
		return false

	player.stream = AudioStreamWAV.load_from_file(file)
	player.play()
	current_file = file
	current_id = id
	_playing_id[speaker] = id
	history.append(id)
	_show(entry)
	line_started.emit(id)
	return true


func stop() -> void:
	for speaker in _playing_id.keys().duplicate():
		var player := _player_for(speaker)
		if player != null:
			player.stop()
	_playing_id.clear()
	current_id = ""
	subtitles.visible = false


## Start a line over the top of the one that is playing, and cut the old one.
func _cut() -> void:
	for speaker in _playing_id.keys().duplicate():
		var player := _player_for(speaker)
		if player != null and player.playing:
			player.stop()
			var id: String = _playing_id[speaker]
			cut_short.append(id)
			line_cut_short.emit(id)
		_playing_id.erase(speaker)


func _on_finished(speaker: String) -> void:
	_playing_id.erase(speaker)
	await get_tree().create_timer(HOLD_AFTER_END).timeout
	if _playing_id.is_empty():
		subtitles.visible = false
		current_id = ""


func _show(entry: Dictionary) -> void:
	var speaker: String = entry["speaker"]
	speaker_label.text = speaker
	speaker_label.add_theme_color_override(
		"font_color", SPEAKER_COLOUR.get(speaker, Color.WHITE)
	)
	line_label.text = entry["text"]
	subtitles.visible = true


func _player_for(speaker: String) -> AudioStreamPlayer:
	if speaker == "AMANDA":
		return amanda
	if speaker == "SETH":
		return seth
	return null


## The treated render if it exists, the dry one if it does not: a checkout
## without generated audio still plays, which is the difference between rough
## and broken.
func _file_for(entry: Dictionary) -> String:
	var dry := "res://" + str(entry["file"])
	var variant: String = VOICE_VARIANT.get(entry["speaker"], "")
	if variant != "":
		var treated := "%s.%s.wav" % [dry.get_basename(), variant]
		if FileAccess.file_exists(treated):
			return treated
	if FileAccess.file_exists(dry):
		return dry
	return ""


func _load_manifest() -> void:
	var text := FileAccess.get_file_as_string(MANIFEST)
	if text.is_empty():
		push_warning("S4: no manifest.json; run tools/render.py")
		return
	var parsed: Variant = JSON.parse_string(text)
	if parsed is Array:
		for entry in parsed:
			lines[entry["id"]] = entry
