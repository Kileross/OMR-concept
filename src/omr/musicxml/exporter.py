from __future__ import annotations

from xml.etree.ElementTree import Element, SubElement, tostring


def export_musicxml(notes) -> str:
    score = Element("score-partwise", version="3.1")

    part_list = SubElement(score, "part-list")
    score_part = SubElement(part_list, "score-part", id="P1")
    part_name = SubElement(score_part, "part-name")
    part_name.text = "Music"

    part = SubElement(score, "part", id="P1")
    measure = SubElement(part, "measure", number="1")

    attributes = SubElement(measure, "attributes")
    divisions = SubElement(attributes, "divisions")
    divisions.text = "1"

    time = SubElement(attributes, "time")
    beats = SubElement(time, "beats")
    beats.text = "4"
    beat_type = SubElement(time, "beat-type")
    beat_type.text = "4"

    clef = SubElement(attributes, "clef")
    sign = SubElement(clef, "sign")
    sign.text = "G"
    line = SubElement(clef, "line")
    line.text = "2"

    for note_data in notes:
        note = SubElement(measure, "note")
        pitch = SubElement(note, "pitch")

        step = SubElement(pitch, "step")
        step.text = note_data.step

        octave = SubElement(pitch, "octave")
        octave.text = str(note_data.octave)

        duration = SubElement(note, "duration")
        duration.text = str(note_data.duration)

        note_type = SubElement(note, "type")
        note_type.text = "quarter"

    xml_bytes = tostring(score, encoding="utf-8", xml_declaration=True)
    return xml_bytes.decode("utf-8")