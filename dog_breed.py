import numpy

def getScores():
    # This list will be expanded with additional breeds that show up in the
    # returned list from Embark.
    JackRussel = 0
    RatTerrier = 1
    Chihuahua = 2
    Papillion = 3
    Pomeranian = 4
    Schipperke = 5
    Beagle = 6
    Feist = 7
    ItalianGreyhound = 8
    BorderCollie = 9
    Diablito = 10
    GermanGreyhound = 11
    AmericanPitbull = 12
    GoldenRetriever = 13
    GermanShepherd = 14
    Dachshund = 15
    Corgi = 16
    CockerSpaniel = 17
    NUM_BREEDS = 18

    Guesses = {}
    Guesses['Janae'] = {'Logan': numpy.zeros((NUM_BREEDS, 1)), 'Pecan': numpy.zeros((NUM_BREEDS, 1))}
    Guesses['Nolan'] = {'Logan': numpy.zeros((NUM_BREEDS, 1)), 'Pecan': numpy.zeros((NUM_BREEDS, 1))}
    Guesses['Ben'] = {'Logan': numpy.zeros((NUM_BREEDS, 1)), 'Pecan': numpy.zeros((NUM_BREEDS, 1))}
    Guesses['Courtney'] = {'Logan': numpy.zeros((NUM_BREEDS, 1)), 'Pecan': numpy.zeros((NUM_BREEDS, 1))}
    Guesses['Michelle'] = {'Logan': numpy.zeros((NUM_BREEDS, 1)), 'Pecan': numpy.zeros((NUM_BREEDS, 1))}
    Guesses['Sam'] = {'Logan': numpy.zeros((NUM_BREEDS, 1)), 'Pecan': numpy.zeros((NUM_BREEDS, 1))}
    Guesses['Elise'] = {'Logan': numpy.zeros((NUM_BREEDS, 1)), 'Pecan': numpy.zeros((NUM_BREEDS, 1))}
    Guesses['Jorge'] = {'Logan': numpy.zeros((NUM_BREEDS, 1)), 'Pecan': numpy.zeros((NUM_BREEDS, 1))}
    Guesses['David'] = {'Logan': numpy.zeros((NUM_BREEDS, 1)), 'Pecan': numpy.zeros((NUM_BREEDS, 1))}
    Guesses['Katie'] = {'Logan': numpy.zeros((NUM_BREEDS, 1)), 'Pecan': numpy.zeros((NUM_BREEDS, 1))}
    ActualBreeds = {'Logan': numpy.zeros((NUM_BREEDS, 1)), 'Pecan': numpy.zeros((NUM_BREEDS, 1))}

    Guesses['Janae']['Logan'][Papillion] = 0.2
    Guesses['Janae']['Logan'][Pomeranian] = 0.4
    Guesses['Janae']['Logan'][Schipperke] = 0.4
    Guesses['Janae']['Pecan'][JackRussel] = 0.5
    Guesses['Janae']['Pecan'][RatTerrier] = 0.25
    Guesses['Janae']['Pecan'][Chihuahua] = 0.25

    # Update Nolan's guesses

    Guesses['Ben']['Logan'][Schipperke] = 0.3
    Guesses['Ben']['Logan'][Papillion] = 0.3
    Guesses['Ben']['Logan'][BorderCollie] = 0.4
    Guesses['Ben']['Pecan'][JackRussel] = 0.35
    Guesses['Ben']['Pecan'][ItalianGreyhound] = 0.3
    Guesses['Ben']['Pecan'][Chihuahua] = 0.25
    Guesses['Ben']['Pecan'][Beagle] = 0.1

    Guesses['Courtney']['Logan'][Chihuahua] = 0.35
    Guesses['Courtney']['Logan'][Corgi] = 0.25
    Guesses['Courtney']['Logan'][CockerSpaniel] = 0.15
    Guesses['Courtney']['Logan'][GermanShepherd] = 0.13
    Guesses['Courtney']['Logan'][GoldenRetriever] = 0.05
    Guesses['Courtney']['Logan'][Dachshund] = 0.05
    Guesses['Courtney']['Logan'][AmericanPitbull] = 0.02
    Guesses['Courtney']['Pecan'][JackRussel] = 0.85
    Guesses['Courtney']['Pecan'][AmericanPitbull] = 0.1
    Guesses['Courtney']['Pecan'][Chihuahua] = 0.05

    Guesses['Michelle']['Logan'][Schipperke] = 0.6
    Guesses['Michelle']['Logan'][Papillion] = 0.4
    Guesses['Michelle']['Pecan'][JackRussel] = 0.26
    Guesses['Michelle']['Pecan'][ItalianGreyhound] = 0.22
    Guesses['Michelle']['Pecan'][Beagle] = 0.52

    Guesses['Sam']['Logan'][Papillion] = 0.4
    Guesses['Sam']['Logan'][Diablito] = 0.6
    Guesses['Sam']['Pecan'][GermanGreyhound] = 0.2
    Guesses['Sam']['Pecan'][Diablito] = 0.75

    Guesses['Elise']['Logan'][Papillion] = 0.66
    Guesses['Elise']['Logan'][Chihuahua] = 0.26
    Guesses['Elise']['Logan'][Schipperke] = 0.08
    Guesses['Elise']['Pecan'][RatTerrier] = 0.57
    Guesses['Elise']['Pecan'][ItalianGreyhound] = 0.22
    Guesses['Elise']['Pecan'][Chihuahua] = 0.21

    # Update Jorge's guesses

    Guesses['David']['Logan'][Papillion] = 0.5
    Guesses['David']['Logan'][Schipperke] = 0.5
    Guesses['David']['Pecan'][ItalianGreyhound] = 0.25
    Guesses['David']['Pecan'][JackRussel] = 0.25
    Guesses['David']['Pecan'][Beagle] = 0.5

    Guesses['Katie']['Logan'][Schipperke] = 0.5
    Guesses['Katie']['Logan'][Chihuahua] = 0.25
    Guesses['Katie']['Logan'][Papillion] = 0.25
    Guesses['Katie']['Pecan'][Beagle] = 0.25
    Guesses['Katie']['Pecan'][Feist] = 0.25
    Guesses['Katie']['Pecan'][JackRussel] = 0.5

    ActualBreeds['Logan'][Schipperke] = 1
    ActualBreeds['Pecan'][Beagle] = 1

    Scores = {}
    for dog in ActualBreeds:
        print(f'For {dog}:')
        Scores[dog] = {}
        for guesser, guesses in Guesses.items():
            score = 0.0
            for iBreed in range(NUM_BREEDS):
                score += guesses[dog][iBreed] * ActualBreeds[dog][iBreed]
            Scores[dog][guesser] = score
            print(f'   {guesser} gets a score of {score[0]:.3f}')

    for dog in Scores:
        print(f'For {dog}:')
        for guesser, score in sorted(Scores[dog].items(), key=lambda item: item[1], reverse=True):
            print(f'   {guesser} gets a score of {score[0]:.3f}')

if __name__ == '__main__':
    getScores()
