class KnowledgeBase:
    def __init__(self):
        self.relations = {"Geographical object": []}
        self.relation_types=["is_a", "part_of", "located_in", 
                             "washes", "flows_into", "connects_with"]

    def add_relation(self, subj, relation, obj):
        if subj in self.relations.keys():
            self.relations[subj].append((relation, obj))
        else:
            self.relations[subj]=[(relation, obj)]

    def _query(self, start, end, relation_type, visited=None):
        if visited is None:
            visited = set()
        if start == end:
            return True
        visited.add(start)

        for type, obj in self.relations[start]:
            if obj == end and type==relation_type:
                return True
            if obj not in visited and type==relation_type and self._query(obj, end, relation_type, visited):
                return True
        return False
    
    def query(self, start, end):
        ans=False
        for type in self.relation_types:
            ans=ans or self._query(start, end, type)
        return ans
    
    def check(self, obj1, obj2):
        # VALIDATION
        if obj1 not in self.relations.keys() or obj2 not in self.relations.keys():
            print("Objects not found!")
            return False
        
        # QUERY
        if self.query(obj1, obj2) or self.query(obj2, obj1):
            print("Yes")
        else:
            print("No")

kb=KnowledgeBase()

# IS_A
kb.add_relation("Manmade object", "is_a", "Geographical object")
kb.add_relation("Nature object", "is_a", "Geographical object")
kb.add_relation("Land object", "is_a", "Nature object")
kb.add_relation("Water object", "is_a", "Nature object")
kb.add_relation("Continent", "is_a", "Land object")
kb.add_relation("Island", "is_a", "Land object")
kb.add_relation("Mountain", "is_a", "Land object")
kb.add_relation("Mount", "is_a", "Land object")
kb.add_relation("Desert", "is_a", "Land object")
kb.add_relation("Ocean", "is_a", "Water object")
kb.add_relation("Sea", "is_a", "Water object")
kb.add_relation("River", "is_a", "Water object")
kb.add_relation("Lake", "is_a", "Water object")
kb.add_relation("Gulf", "is_a", "Water object")
kb.add_relation("Strait", "is_a", "Water object")
kb.add_relation("Country", "is_a", "Manmade object")
kb.add_relation("City", "is_a", "Manmade object")
kb.add_relation("Capital", "is_a", "City")
kb.add_relation("Volcano", "is_a", "Mount")

# INSTANCES
continents = ["Eurasia", "Africa", "North America", "South America"]
islands = ["Snake island", "Great Britain", "Sicily"]
mountains = ["Alps", "Carpathians", "Alborz", "Andes"]
mounts = ["Everest", "Hoverla", "Montblanc", "Aconcagua"]
volcanos = ["Kilimanjaro", "Vesuvio", "Damavand"]
deserts = ["Sahara", "Gobi", "Arabian desert"]
oceans = ["Atlantic ocean", "Indian ocean", "Pacific ocean"]
seas = ["Black sea", "Azov sea", "Arabian sea", "Yellow sea"
        "Red sea", "Mediterranean sea", "North sea"]
rivers = ["Amazon", "Danube", "Rhein", "Nile", "Indus"]
lakes = ["Svitiaz", "Victoria", "Bodensee"]
gulfs = ["Mexican gulf", "Persian gulf", "Bay of Bengal"]
straits = ["Drake passage", "Bab-el-Mandeb strait", "Hormoz strait"]
countries = ["Ukraine", "USA", "France", "Germany",
             "Argentina", "Yemen", "Iran", "India", "Tanzania",
             "Brazil", "Egypt", "China", "Italy", "United Kingdom"]
cities = ["Lviv", "New York", "Cherkasy", "Munich"]
capitals = ["Kyiv", "Paris", "Washington", "Berlin"]

objects=[(continents, "Continent"), (islands, "Island"), (mounts, "Mount"), 
         (mountains, "Mountain"), (volcanos, "Volcano"), (deserts, "Desert"),
         (oceans, "Ocean"), (seas, "Sea"), (rivers, "River"), (lakes, "Lake"),
         (gulfs, "Gulf"), (straits, "Strait"), (countries, "Country"),
         (cities, "City"), (capitals, "Capital")]

for instances, prac_class in objects:
    for instance in instances:
        kb.add_relation(instance, "is_a", prac_class)

# LOCATED_IN (CONTINENTS)
north_am=["USA"]
south_am=["Argentina", "Brazil"]
eurasia=["Ukraine", "France", "Germany", "Italy", "United Kingdom", "Iran", "Yemen", "India", "China"]
africa=["Egypt", "Tanzania"]

locations = [(north_am, "North America"), (south_am, "South America"), 
             (eurasia, "Eurasia"), (africa, "Africa")]

for instances, location in locations:
    for instance in instances:
        kb.add_relation(instance, "located_in", location)

# LOCATED_IN (COUNTRIES)
usa=["Washington", "New York"]
argentina=["Andes", "Aconcagua"]
brazil=["Amazon"]
ukraine=["Carpathians", "Hoverla", "Svitiaz", "Kyiv", "Lviv", "Snake island", "Cherkasy"]
france=["Alps", "Montblanc", "Paris"]
germany=["Alps", "Bodensee", "Berlin", "Munich", "Rhein", "Danube"]
italy=["Alps", "Sicily", "Vesuvio"]
uk=["Great Britain"]
iran=["Alborz", "Damavand"]
yemen=["Arabian desert"]
china=["Gobi"]
india=["Indus"]
egypt=["Nile"]
tanzania=["Victoria", "Kilimanjaro"]

locations = [(usa, "USA"), (argentina, "Argentina"), (brazil, "Brazil"), (ukraine, "Ukraine"),
            (france, "France"), (germany, "Germany"), (italy, "Italy"), (uk, "United Kingdom"),
            (iran, "Iran"), (yemen, "Yemen"), (china, "China"), (india, "India"),
            (egypt, "Egypt"), (tanzania, "Tanzania")]

for instances, location in locations:
    for instance in instances:
        kb.add_relation(instance, "located_in", location)

# PART_OF
atlantic=["Black sea", "Azov sea", "Mediterranean sea", 
          "North sea", "Drake passage", "Mexican gulf"]
indian=["Bab-el-Mandeb strait", "Arabian sea", "Hormoz strait", 
        "Persian sea", "Bay of Bengal"]
pacific=["Yellow sea", "Drake passage"]

components=[(atlantic, "Atlantic ocean"), (indian, "Indian ocean"), (pacific, "Pacific ocean")]

for parts, ocean in components:
    for part in parts:
        kb.add_relation(part, "part_of", ocean)

# WASHES
usa=["Mexican gulf", "Atlantic ocean", "Pacific ocean"]
argentina=["Atlantic ocean"]
brazil=["Atlantic ocean"]
ukraine=["Black sea", "Azov sea"]
france=["North sea", "Mediterranean sea"]
germany=["North sea"]
italy=["Mediterranean sea"]
uk=["North sea", "Atlantic ocean"]
iran=["Persian gulf", "Hormoz strait", "Arabian sea"]
yemen=["Bab-el-Mandeb strait", "Arabian sea"]
china=["Yellow sea"]
india=["Arabian sea", "Bay of Bengal", "Indian ocean"]
egypt=["Mediterranean sea", "Red sea"]
tanzania=["Indian ocean"]
gb=["North sea"]
sicily=["Mediterranean sea"]
si=["Black sea"]

locations = [(usa, "USA"), (argentina, "Argentina"), (brazil, "Brazil"), (ukraine, "Ukraine"),
            (france, "France"), (germany, "Germany"), (italy, "Italy"), (uk, "United Kingdom"),
            (iran, "Iran"), (yemen, "Yemen"), (china, "China"), (india, "India"),
            (egypt, "Egypt"), (tanzania, "Tanzania"),
            (gb, "Great Britain"), (sicily, "Sicily"), (si, "Snake island")]

for instances, location in locations:
    for instance in instances:
        kb.add_relation(instance, "washes", location)

# FLOWS_INTO
kb.add_relation("Amazon", "flows_into", "Atlantic ocean")
kb.add_relation("Danube", "flows_into", "Black sea")
kb.add_relation("Rhein", "flows_into", "North sea")
kb.add_relation("Nile", "flows_into", "Mediterranean sea")
kb.add_relation("Indus", "flows_into", "Arabian sea")

# CONNECTS_WITH
drake=["Atlantic ocean", "Pacific ocean"]
babelmandeb=["Red sea", "Arabian sea"]
hormoz=["Persian gulf", "Arabian sea"]

connections=[(drake, "Drake passage"), (babelmandeb, "Bab-el-Mandeb strait"), (hormoz, "Hormoz strait")]

for waters, strait in connections:
    for water in waters:
        kb.add_relation(strait, "connects_with", water)
     
# QUERIES
while True:
    obj1=input("Object 1: ")
    obj2=input("Object 2: ")
    if obj1=="" and obj2=="":
        break
    kb.check(obj1, obj2)