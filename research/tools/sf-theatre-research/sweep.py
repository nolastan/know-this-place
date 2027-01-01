"""Sweep the WPA San Francisco Theatre Research OCR volumes for street numbers.

Usage: python3 sweep.py <corpus-dir> > hits.jsonl
Prints one JSON line per numbered-address mention, with ~300 chars of context,
for the reader to judge (most are burned-district theatres or private homes).
"""
import json, re, sys
from pathlib import Path

STREETS = ("Market|Mission|Howard|Folsom|Kearny|Kearney|Montgomery|Sansome|Battery|Front|Davis|Drumm|"
    "Stockton|Powell|Mason|Taylor|Jones|Leavenworth|Hyde|Larkin|Polk|Van Ness|Franklin|Gough|Octavia|Laguna|"
    "Buchanan|Webster|Fillmore|Steiner|Pierce|Scott|Divisadero|Broderick|Baker|Lyon|Central|Masonic|"
    "California|Sacramento|Clay|Washington|Jackson|Pacific|Broadway|Vallejo|Green|Union|Filbert|Greenwich|"
    "Lombard|Chestnut|Francisco|Bay|North Point|Beach|Pine|Bush|Sutter|Post|Geary|O'Farrell|OFarrell|Ellis|"
    "Eddy|Turk|Golden Gate|McAllister|Fulton|Grove|Hayes|Fell|Oak|Page|Haight|Waller|Hermann|Duboce|"
    "Valencia|Guerrero|Dolores|Church|Sanchez|Noe|Castro|Shotwell|Folsom|Harrison|Bryant|Brannan|Townsend|"
    "Sixteenth|Seventeenth|Eighteenth|Nineteenth|Twentieth|Twenty-[a-z]+|16th|17th|18th|19th|20th|21st|22nd|"
    "22d|23rd|23d|24th|25th|26th|First|Second|Third|Fourth|Fifth|Sixth|Seventh|Eighth|Ninth|Tenth|Eleventh|"
    "Twelfth|1st|2nd|2d|3rd|3d|4th|5th|6th|7th|8th|9th|10th|11th|12th|Columbus|Grant|Dupont|Commercial|"
    "Merchant|Waverly|Spofford|Ross|Washington|Clement|Irving|Judah|Taraval|Ocean|Mission|Haight|"
    "Hayes|Jessie|Minna|Natoma|Tehama|Clementina|Stevenson|Embarcadero|Steuart|Spear|Main|Beale|Fremont|"
    "First|Ecker|Annie|New Montgomery|Hawthorne|Third|Sutter|Taylor|Trinity|Kearny|Polk|Larkin|Bartlett|"
    "Capp|South Van Ness|Potrero|Army|Cortland|Mission|Geneva|Lincoln|Parker|Arguello|Balboa|Cabrillo|"
    "Anza|Fulton|Clement|Funston|Park Presidio|Stanyan|Cole|Clayton|Ashbury|Belvedere|Shrader|Cherry|Lake|"
    "Jefferson|Stockton|Vandewater|Kearny|Bay|Leidesdorff|Hardie|Belden|Claude|Maiden|Tillman|Morton|"
    "Opera|Fern|Austin|Hemlock|Cedar|Myrtle|Olive|Willow|Ellis|Bush|Jones")
PAT = re.compile(r"(?<![\d$,.])(\d{1,4}(?:[-–]\d{1,4})?)\s+(%s)\b(\s+(?:street|st\.?|avenue|ave\.?|place|boulevard|blvd\.?))?" % STREETS, re.I)
YEAR = re.compile(r"\b(18[4-9]\d|19[0-4]\d)\b")

def main(d):
    for f in sorted(Path(d).glob("*.txt")):
        t = re.sub(r"\s+", " ", f.read_text(errors="replace"))
        for m in PAT.finditer(t):
            num = m.group(1)
            n = int(re.split(r"[-–]", num)[0])
            # bare years and small numbers followed by a street word are mostly prose
            if 1840 <= n <= 1950 and not m.group(3):
                continue
            ctx = t[max(0, m.start() - 220): m.end() + 160]
            yrs = YEAR.findall(t[max(0, m.start() - 1500): m.end() + 300])
            print(json.dumps({"vol": f.stem, "offset": m.start(), "number": num,
                              "street": m.group(2), "type": (m.group(3) or "").strip(),
                              "near_years": yrs[-4:], "context": ctx}))

if __name__ == "__main__":
    main(sys.argv[1])
