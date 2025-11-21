from music21 import stream, note, chord, key, tempo, meter

def create_sonata():
    # Create the main score
    score = stream.Score()
    score.append(tempo.MetronomeMark(number=120))
    score.append(meter.TimeSignature('4/4'))
    score.append(key.Key('C'))

    # Exposition: Theme in C major
    exposition = stream.Part()
    exposition.append([note.Note('C4', quarterLength=1),
                      note.Note('E4', quarterLength=1),
                      note.Note('G4', quarterLength=1),
                      note.Note('C5', quarterLength=1)])
    score.append(exposition)

    # Development: Modulate to G major
    development = stream.Part()
    development.append(key.Key('G'))
    development.append([note.Note('G4', quarterLength=1),
                       note.Note('B4', quarterLength=1),
                       note.Note('D5', quarterLength=1),
                       note.Note('G5', quarterLength=1)])
    score.append(development)

    # Recapitulation: Return to C major
    recapitulation = stream.Part()
    recapitulation.append(key.Key('C'))
    recapitulation.append([note.Note('C4', quarterLength=1),
                          note.Note('E4', quarterLength=1),
                          note.Note('G4', quarterLength=1),
                          note.Note('C5', quarterLength=1)])
    score.append(recapitulation)

    return score

# Generate and show the sonata
sonata = create_sonata()
sonata.show('midi')  # Use 'midi' or 'musicxml' to play or view in notation software