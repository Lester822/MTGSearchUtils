
import scryfall
import time

def cheapestSearch(cardName):
    searchEngine = scryfall.CardSearch()
    values = searchEngine.getCheapestPrinting(cardName)
    if values is not None:
        return f'Cheapest of {cardName} -> USD: {values[0]} | USD FOIL: {values[1]} | EUR: {values[2]} | EUR FOIL: {values[3]}'
    return f'No Card Found with Name {cardName}'

def cheapestListSearch():
    searchEngine = scryfall.CardSearch()
    inputFile = open("cardList.txt", "r")
    outputFile = open("cardList_prices.csv", "w")
    
    finalOutput = ['Card Name, USD, USD FOIL, EUR, EUR FOIL\n']
    cards = inputFile.readlines()

    for card in cards:
        cardName = card.strip().replace(",", "")
        values = searchEngine.getCheapestPrinting(cardName)
        if values is not None:
            finalOutput.append(f'{cardName},{values[0]},{values[1]},{values[2]},{values[3]}\n')
        else:
            finalOutput.append(f'{cardName} - NO CARD FOUND')
        time.sleep(2)
    
    outputFile.writelines(finalOutput)
    inputFile.close()
    outputFile.close()

def main():
    cheapestListSearch()

if __name__ == "__main__":
    main()