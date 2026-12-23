"""Build board-measures-1967-1997.json: the city's leases (drafted by leases.py) and the hand-read
measures below (sites approved for clinics and programs, purchases, transfers, sales, namings).
Usage: python3 curate.py <ldraft.json> <measures.json> <out.json>"""
import json,re,sys
from addr import parse
ld=json.load(open(sys.argv[1])); M={r['n']:r for r in json.load(open(sys.argv[2]))}
MON='January February March April May June July August September October November December'.split()
ART=re.compile(r'^(?:a|an|the|offices|office|court|off-street|parking|exclusive|temporary|information|administrative|proposed|project|rental|various|general)\b')
def lease_desc(r):
    p=r['purpose']
    p=re.sub(r'^Public Health(?:\'s)?\b',"Department of Public Health's",p)
    p=re.sub(r'^Public Works(?:\'s)?\b',"Department of Public Works'",p)
    p=re.sub(r'^Pul\)lic','Public',p).replace('Pul)lic','Public').replace('c»f','of')
    p=re.sub(r'^use as\s+','',p)
    p=re.sub(r'\s+by\s+(?:the\s+)?(Art Commission|Parking Authority|Department of Public Health)$',r' of the \1',p)
    the='' if ART.match(p) else 'the '
    frm=' from the %s'%r['public_lessor'] if r['public_lessor'] else ''
    v={'lease':'authorised the city to lease space here%s for %s%s','sublease':'authorised the city to sublease space here%s for %s%s',
       'extension':'authorised extending the city\'s lease of space here%s for %s%s','renewal':'authorised renewing the city\'s lease of space here%s for %s%s',
       'amendment':'amended the city\'s lease of space here%s for %s%s'}[r['act']]%(frm,the,p)
    d='The Board of Supervisors '+v
    return d+(' (%s).'%r['measure'] if r['measure'] else '.')
# hand-read measures: n, address as written, kind, description (measure appended), optional date/measure/file override
H=[
(78,'3131 Sixteenth Street','occupancy','approved this site for a mental health facility run by the Mission Outreach program'),
(91,'1520 Stockton Street','occupancy','approved this site for a mental health facility of the Northeast Mental Health Center'),
(100,'501 Hayes Street','occupancy','approved this site for a mental health facility, the Social Skills Center of Pacific Medical Center'),
(108,'1345 Ocean Avenue','occupancy','approved this site for a mental health facility run by the San Francisco Council of Churches'),
(114,'4343 Third Street','occupancy','approved this site for a mental health facility run by the San Francisco Council of Churches'),
(115,'272 Ninth Street','occupancy','approved this site for a mental health facility of Pacific Medical Center'),
(154,'77-79 Cortland Avenue','occupancy','approved this site for a mental health facility run by Progress Foundation'),
(174,'2418 Clement Street','occupancy','approved this site for a substance abuse facility, the Henry Ohlhoff House counseling center'),
(188,'73 Anderson Street','occupancy','approved this site for a mental health facility run by Progress Foundation'),
(191,'117 Clement Street','occupancy','approved this site for a mental health facility run by Project Title XVI'),
(194,'1724-28 Steiner Street','occupancy','approved this site for a mental health facility run by Liberation House'),
(195,'451-453 Clement Street','occupancy','approved this site for a mental health facility run by Psychiatric Day Centers, Inc.'),
(202,'428 Jessie Street','occupancy','approved this site for a mental health facility of the Northeast Mental Health District'),
(205,'296 Divisadero Street','occupancy','approved this site for a mental health facility run by Project Bay, a drug abuse program contract agency'),
(208,'635 Divisadero Street','occupancy','approved this site for a mental health facility, the Young Adults Early Intervention Drug Treatment Program'),
(221,'259-265 Hyde Street','occupancy','approved this site for a mental health facility, the Tenderloin Outreach Program of Pacific Medical Center'),
(225,'191 Golden Gate Avenue','occupancy','approved this site for a mental health facility run by the San Francisco Council of Churches'),
(230,'3654 Balboa Street','occupancy','approved this site for a mental health facility run by Richmond Area Multi-Services, Inc.'),
(231,'942 Market Street','occupancy','approved this site for the San Francisco Council of Churches\' mental health case management program'),
(233,'1789 Forty-fifth Avenue','occupancy','approved this site for a mental health facility of Children\'s Hospital'),
(250,'2401 Keith Street','occupancy','transferred the city property here from the Mayor\'s jurisdiction to the Department of Public Health for a medical outpatient clinic'),
(274,'2001 Van Ness Avenue','occupancy','approved this site for a mental health outpatient clinic of the Department of Public Health\'s Division of Forensic Services'),
(282,'965 Mission Street','occupancy','approved this site for substance abuse treatment by Chemical Awareness and Treatment Services, Inc., its Counseling Services for Drinking Drivers'),
(283,'440 Potrero Avenue','occupancy','approved this site for substance abuse treatment by Horizons Unlimited of San Francisco, Inc.'),
(288,'398 Haight Street','sale','accepted the conveyance of this property to the city'),
(288,'220 Pierce Street','sale','accepted the conveyance of this property to the city'),
(369,'398 Haight Street','sale','revised the conditions on the city\'s conveyance of this property to the Tenderloin Neighborhood Development Corporation'),
(369,'220 Pierce Street','sale','revised the conditions on the city\'s conveyance of this property to the Tenderloin Neighborhood Development Corporation'),
(321,'760 Harrison Street','occupancy','approved moving the South of Market Mental Health Clinic here from 471 Jessie Street'),
(321,'471 Jessie Street','occupancy','approved moving the South of Market Mental Health Clinic from here to 760 Harrison Street'),
(379,'342 Harriet Street','occupancy','approved moving the Hyde Street Methadone Clinic here'),
(389,'1326 Fourth Avenue','occupancy','approved this site for a delinquency prevention facility run by Youth Advocates, Inc., until 30 August 1977'),
(405,'356 Seventh Street','occupancy','transferred the city property here from the Fire Department to the Department of Public Health for a venereal disease clinic'),
(408,'890 Hayes Street','occupancy','approved this site for a substance abuse facility, Acceptance House of the Pride Foundation'),
(416,'264 Valencia Street','occupancy','approved this site for a substance abuse facility, the Iris Project of the Center for Education and Mental Health'),
(423,'2490 Sixteenth Street','occupancy','approved Room 107 here for the Mobile Assistance Patrol of California Alcoholism Treatment Services'),
(478,'455 Valencia Street','sale','appropriated $83,500 for the Art Commission to buy and renovate the building'),
(487,'331-333 Turk Street','sale','authorised buying the property from the Hotel Service Workers Union Local 283 hall association for $178,500, for a Department of Public Health senior citizens\' center'),
(496,'934 Brannan Street','sale','authorised buying the property for $229,850 for the Art Commission'),
(504,'75 Townsend Street','occupancy','approved this site for a substance abuse facility, the Harriet Street Clinic of Bay Area Addiction Research and Treatment, Inc.'),
(785,'155 Grove Street','occupancy','accepted a $20,000 gift from the Herbst Foundation on condition that the Art Commission keep its art gallery here, or in a comparable place, for five years'),
(552,'333 Turk Street','occupancy','approved this site for the Senior Homeless Outreach and Re-entry Program of the North of Market Senior Center'),
(553,'400 Valencia Street','occupancy','approved this site for an outreach program for homeless Vietnam-era veterans run by Swords to Plowshares'),
(561,'2335 Irving Street','occupancy','approved this site for a children\'s day treatment program of Children\'s Hospital of San Francisco'),
(575,'277 Golden Gate Avenue','occupancy','authorised a licence from Hastings College of the Law to use the building temporarily as a homeless shelter while the multi-service center at 1001 Polk Street was built'),
(630,'646 Clay Street','sale','authorised acquiring the property at no cost from the federal Department of Health, Education and Welfare, for the Department of Public Health'),
(640,'166-170 Otis Street','sale','authorised taking this property, with 1350 Jessie Street, by eminent domain as the site of an administrative office building for the Department of Social Services, at no more than $390,000'),
(677,'585 Bush Street','occupancy','transferred the city property here from the Department of Social Services to the Real Estate Department, to enlarge the Sutter-Stockton parking garage'),
(710,'1001 Polk Street','alteration','adopted the environmental finding for converting the four-storey office building into an emergency shelter of 225 beds for homeless men and women, and for the city\'s purchase of it'),
(745,'1745-1765 California Street','alteration','adopted the environmental finding for converting the vacant automobile sales and service building into a grocery store of about 24,600 square feet, with a new two-level garage of 98 spaces'),
(750,'1003 Turk Street','building','set aside land here in the Margaret S. Hayward Playground for a new combined emergency communications center'),
(773,'456 McAllister Street','sale','authorised the city to buy an option on the air rights above the Society of California Pioneers\' building'),
(784,'349-365 Seventh Street','sale','authorised exercising the city\'s option to buy the McCormick Trust property, with 45 Cleveland Street, paying a further $4,360,500 from the Park and Open Space fund'),
(842,'965 Clay Street','sale','approved a deferred loan to the Chinese Historical Society of America to buy the property and convert it into a national learning center and Chinese history museum'),
(852,'25 Van Ness Avenue','sale','appropriated $1,236,019 for the city\'s purchase of the building'),
(855,'270 Masonic Avenue','alteration','authorised up to $10,000,000 in revenue bonds for Irwin Memorial Blood Centers to expand its operations at 270 and 250 Masonic Avenue'),
(858,'6025 Third Street','occupancy','approved this site for the relocated Bayview Hunters Point Methadone Treatment Clinic'),
(877,'333 Valencia Street','occupancy','approved this site for a substance abuse treatment facility, the IRIS Project of the Women\'s Institute for Mental Health'),
(879,'101 Taylor Street','alteration','approved applying for state historic preservation grant funds for the Hyland Hotel project'),
(882,'425 Divisadero Street','occupancy','approved this site for a crisis intervention program, the Comprehensive Child Crisis Service of Children\'s Hospital of San Francisco'),
(883,'885 Bryant Street','occupancy','approved this site for a substance abuse facility, the Substance Abuse Referral Unit of the San Francisco Pretrial Diversion Project'),
(898,'479 Natoma Street','sale','found the Redevelopment Agency\'s sale of the property to Asian, Inc. for low-income housing consistent with the South of Market Earthquake Recovery Redevelopment Plan'),
(836,'980 Howard Street','sale','found the Redevelopment Agency\'s sale of the property to Todland, Inc. for low-income housing, especially for physically disabled people, consistent with the South of Market Earthquake Recovery Redevelopment Plan'),
(35,'850 Bryant Street','designation','named the Hall of Justice here the Thomas J. Cahill Hall of Justice'),
(40,'401 Van Ness Avenue','occupancy','authorised an agreement with the War Memorial trustees to move the Mayor, the Board of Supervisors, the City Attorney and the Law Library into the Veterans Building temporarily'),
(803,'246-250 Eddy Street','sale','authorised taking the property by eminent domain for the Open Space Program'),
(124,'248 Sixth Street','sale','authorised acquiring the property for the Open Space Acquisition and Park Renovation Program'),
(251,'250 Noe Street','sale','authorised taking the property by eminent domain for the Open Space Program'),
(514,'82-86 Coleridge Street','sale','authorised acquiring the property for open space'),
(15,'3626 Balboa Street','occupancy','approved this site for the Richmond Maxi Center'),
(166,'275 Hayes Street','occupancy','took over a lease of the ground floor and balcony of the Nourse Auditorium for Superior Court courtrooms'),
(355,'3330 Geary Boulevard','occupancy','took over a state lease here for the Department of Public Health\'s Office of Mental Health Social Services'),
(871,'2868 Mission Street','sale','authorised buying the building for the Mission Community Cultural Facility (Resolution No. 959-76), and on 13 December appropriated $400,000 for the Art Commission to buy it (Ordinance No. 491-76)',{'date':'1976-12-06','measure':'','file':'515-76'}),
(383,'117 Broad Street','sale','authorised selling the property here as surplus to the Fire Department',{'date':'1977-02-22','measure':'Ordinance No. 77-77'}),
(707,'695 Bryant Street','sale','appropriated $1,500,000 for the Department of Social Services to buy the building at 695 Bryant and 525 Fifth Street as an emergency shelter for homeless men',{'date':'1990-10-09','measure':'Ordinance No. 340-90'}),
]
# wording fixed by hand after reading every draft that lands on a page (id -> description)
FIXD={
 '1550 Evans Avenue|1989-03-06':"The Board of Supervisors authorised the city to sublease offices and sixty parking spaces here for the Department of Public Works' Clean Water Program (Resolution No. 168-89).",
 '6221 Geary Boulevard|1973-07-30':"The Board of Supervisors authorised the city to lease space here from Crippled Children and Adults of San Francisco, Inc. for the Mayor's Office of Emergency Services (Resolution No. %s).",
 '1715 Yosemite Avenue|1988-08-22':"The Board of Supervisors renewed a lease of the property here for Young Community Developers, waiving $7,000 of back rent (Ordinance No. 385-88).",
 '1380 Howard Street|1987-10-13':"The Board of Supervisors authorised the city to lease space here for the proposed consolidation of several city departments (Resolution No. 932-87).",
 '333 Golden Gate Avenue|1978-03-06':"The Board of Supervisors authorised the city to lease space here for the Department of Public Works' Bureau of Architecture (Resolution No. 173-78).",
 '770 Golden Gate Avenue|1984-07-24':"The Board of Supervisors authorised the city to lease space here for the Department of Public Works' Clean Water Program (Resolution No. 616-84).",
 '255-59 Hyde Street|1976-11-15':"The Board of Supervisors authorised the city to lease space here for a Department of Public Health methadone facility (Resolution No. 899-76).",
 '1111 Market Street|1985-09-16':"The Board of Supervisors authorised extending the city's lease of space here for the Department of Public Health's AIDS administrative and research offices (Resolution No. 848-85).",
 '555 Polk Street|1990-05-29':"The Board of Supervisors authorised the city to lease space here for the Superior Court while the cost of renovating space for more courtrooms was worked out (Resolution No. %s).",
 '875 Stevenson Street|1994-03-21':"The Board of Supervisors authorised the city to lease space here for city departments moving out of City Hall temporarily (Resolution No. 254-94).",
 '100 McAllister Street|1986-03-10':"The Board of Supervisors authorised the city to lease space here from the Hastings College of the Law for the Controller's Office (Resolution No. 174-86).",
 '444 Sixth Street|1986-05-27':"The Board of Supervisors authorised the city to lease space here for the Department of Public Health and the Sheriff (Resolution No. 458-86).",
 '1005 Market Street|1975-07-07':"The Board of Supervisors authorised the city to lease space here for the Sheriff's Office, for its Management Improvement and Career Development Grant program (Resolution No. 503-75).",
 '2690 Jennings Street|1973-03-26':"The Board of Supervisors authorised the city to lease space here for a methadone maintenance clinic (Resolution No. 199-73)."
}
def PRIV(t):
    # lessors named in a lease title never leave the corpus: people are barred, and firms add nothing here
    t=re.sub(r'(?i)\b(with|from)\s+.{2,140}?,?\s+(?:as\s+|a\s+)?\(?(?:sub)?lessors?\)?',r'\1 [lessor]',t)
    t=re.sub(r'(?i)(Street|Avenue),\s+[^,]{2,60},\s+lessors?',r'\1, [lessor]',t)
    t=re.sub(r'(?i)\S{0,2}(?:ith|nth)\s+[^\[]{2,140}?,?\s+(?:as\s+)?(?:sub)?lessors?','with [lessor]',t)  # OCR: vnth, Mith, >vith
    t=re.sub(r'from\s+[A-Z][\w.]+(?:\s+[A-Z][\w.]+){0,3},\s+et al\.?','from [seller]',t)
    return re.sub(r'(?i)\([^()]{0,80}lessors?[^()]*\)','([lessor])',t)
F=[];i=0
def mk(date,item,addr_w,kind,desc,measure,fil,raw,conf='high'):
    global i
    a=parse(re.sub(r'\s*-\s*','-',addr_w)); i+=1
    y,m,dd=date.split('-'); longd='%s %d, %s'%(MON[int(m)-1],int(dd),y)
    lab='Journal of Proceedings, Board of Supervisors of the City and County of San Francisco, %s'%longd+(', File %s'%fil if fil else '')+(', %s'%measure if measure else '')
    ex=dict(meeting=date,item=item,record_date=int(y))
    if fil: ex['file']=fil
    if measure: ex['measure']=measure
    if a['range']: ex['address_range_as_recorded']=a['range']
    return dict(id='board-measures-1967-1997-%04d'%i,date=date,date_precision='day',kind=kind,address_as_written=addr_w,
        street_number=a['street_number'],street_name=a['street_name'],street_type=a['street_type'],description=desc,extra=ex,
        citation=dict(label=lab,url='https://archive.org/details/'+item,corpus_path='research/corpora/sf-supervisors-journal/%s.txt'%item,locator='meeting of %s'%longd+(', File %s'%fil if fil else '')),
        raw=dict(text=re.sub(r'\s+',' ',PRIV(raw))[:300]),confidence=conf,resolution=dict(status='unresolved'))
skipped=0
for r in ld:
    if not r['purpose'] or len(r['purpose'])<4: skipped+=1; continue
    f=mk(r['date'],r['item'],r['addr'],'occupancy',lease_desc(r),r['measure'],r['file'],r['full'])
    k=f['address_as_written']+'|'+f['date']
    if k in FIXD:
        f['description']=FIXD[k].replace('%s',(r['measure'] or '').replace('Resolution No. ',''))
        f['note']='Description reworded by hand from the drafted template; the title\'s wording was garbled or awkward.'
    F.append(f)
for h in H:
    n,aw,kind,desc=h[:4]; ov=h[4] if len(h)>4 else {}
    r=M[n]; meas=ov.get('measure',r['measure'])
    d='The Board of Supervisors '+desc+(' (%s).'%meas if meas else '.')
    F.append(mk(ov.get('date',r['date']),r['item'],aw,kind,d,meas,ov.get('file',r['file']),r['title']))
doc=dict(source_id='sf-supervisors-journal',batch='board-measures-1967-1997',read_on='2026-12-23',
 notes='Board of Supervisors measures at a numbered street address, 1967-1997 (volumes 62-92), other than zoning, landmark designations and condominium maps: the city\'s leases of buildings for its departments, sites approved for clinics and programs run under contract with the Department of Public Health, purchases, transfers of jurisdiction and sales of city property, and a few namings and environmental findings. Candidates from a scan of every measure title in the OCR for a street number (scan.py); leases drafted from their titles one per building and tenant, the earliest adopted new lease or else the earliest extension (leases.py); every other measure read by hand (curate.py). Private lessors and sellers who are people are left out; supervisors are not named.',
 coverage=dict(unit='volumes',examined=65,mentions=1038,remaining='Titles the OCR split before the street number, assessment-cost confirmations for code-enforcement work on private buildings, nuisance abatements, street closings, liquor-licence findings, tax cancellations and appropriations for routine repairs were left out. %d lease titles naming no use were not taken.'%skipped,
   note='3,311 address-bearing measure titles in 65 items; 1,038 of them leases, purchases, sales and other measures, 911 after duplicates, 814 adopted; 480 adopted lease titles drafted into building-tenant rows.'),findings=F)
json.dump(doc,open(sys.argv[3],'w'),indent=2,ensure_ascii=False); open(sys.argv[3],'a').write('\n')
print(len(F),'findings;',skipped,'leases with no use skipped')
