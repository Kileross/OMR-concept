from omr.musicxml.exporter import export_musicxml
from omr.parsing.pitch_parser import ParsedNote


def test_export_musicxml_contains_note():
    notes = [ParsedNote(step="C", octave=4, duration=1)]
    xml = export_musicxml(notes)

    assert "<score-partwise" in xml
    assert "<step>C</step>" in xml
    assert "<octave>4</octave>" in xml