import pandas as pd

# Maps 26worldcup's naming -> your historical dataset's naming
name_fixes = {
    "Korea Republic": "South Korea",
    "Côte d'Ivoire": "Ivory Coast",
    "USA": "United States",
    "Türkiye": "Turkey",
    "Cabo Verde": "Cape Verde",
    "Congo DR": "DR Congo",
    "IR Iran": "Iran",
    "Czechia": "Czech Republic",
}
team_map = pd.read_csv('data/raw/team_code_map.csv')
team_map['name'] = team_map['name'].replace(name_fixes)

print(team_map[team_map['name'].isin(name_fixes.values())])

team_map.to_csv('data/raw/team_code_map.csv', index=False)