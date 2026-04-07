import json
import requests

def noneUtil(value):
    if value is None:
        return 9999999999990
    else:
        return float(value)

class CardSearch:
    SEARCHLINK = "http://api.scryfall.com/cards/search?q="
    
    NAMELINK = "https://api.scryfall.com/cards/named?exact="
    FUZZYNAMELINK = "https://api.scryfall.com/cards/named?fuzzy="

    lastResult = None
    def __init__(self):
        pass

    def _scryfallQuery(self, link):
        response = requests.get(link)
        response = response.content.decode('utf8')
        data = json.loads(response)
        if 'data' in data.keys():
            return data['data']
        else:
            return None
    
    # LINK MAKERS
        
    def _makeSearchLink(self, searchString):
        return self.SEARCHLINK + searchString
    
    def _makeNameLink(self, name):
        return self.NAMELINK + name
    
    def _makeFuzzyNameLink(self, name):
        return self.FUZZYNAMELINK + name
    
    # INDIVIDUAL CARD SEARCH
    
    def exactCardSearch(self, cardName):
        return self._scryfallQuery(self._makeNameLink(f'"{cardName}"'))
    
    def fuzzyCardSearch(self, cardName):
        return self._scryfallQuery(self._makeFuzzyNameLink(f'"{cardName}"'))
    
    # MULTI-CARD SEARCH
    
    def genericCardSearch(self, search):
        return self._scryfallQuery(self._makeSearchLink(search))
    
    def exactCardPrintingsSearch(self, cardName):
        return self._scryfallQuery(self._makeSearchLink(f'!"{cardName}"&unique=prints'))
    
    # UTILITIES

    def getCheapestPrinting(self, cardName):
        cards=self.exactCardPrintingsSearch(cardName)
        blank_bad_card = {'prices': {'usd':None, 'usd_foil':None, 'eur':None, 'eur_foil':None}}
        if cards is not None:
            cheapestUSD = blank_bad_card
            cheapestUSDFOIL = blank_bad_card
            cheapestEUR = blank_bad_card
            cheapestEURFOIL = blank_bad_card
           
            for card in cards:
                if noneUtil(card['prices']['usd']) < noneUtil(cheapestUSD['prices']['usd']):
                    if card['name'].upper() == cardName.upper():
                        cheapestUSD = card
                if noneUtil(card['prices']['usd_foil']) < noneUtil(cheapestUSDFOIL['prices']['usd_foil']):
                    cheapestUSDFOIL = card
                if noneUtil(card['prices']['eur']) < noneUtil(cheapestEUR['prices']['eur']):
                    cheapestEUR = card
                if noneUtil(card['prices']['eur_foil']) < noneUtil(cheapestEURFOIL['prices']['eur_foil']):
                    cheapestEURFOIL = card

            return (cheapestUSD['prices']['usd'], cheapestUSDFOIL['prices']['usd_foil'], cheapestEUR['prices']['eur'], cheapestEURFOIL['prices']['eur_foil'])
        else:
            return None
