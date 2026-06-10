full_dot = '●'
empty_dot = '○'
def create_character(character, strength, intelligence, charisma):
  if not isinstance(character, str):
    return'The character name should be a string'  
  if character == "":
    return'The character should have a name'
  if len(character)>10:
    return'The character name is too long'
  if " " in character:
    return'The character name should not contain spaces'
  if not isinstance(strength, int) or not isinstance(intelligence, int) or not isinstance(charisma, int):
    return'All stats should be integers' 
  if strength < 1 or charisma < 1 or intelligence < 1:
    return'All stats should be no less than 1'  
  if strength > 4 or charisma > 4 or intelligence > 4:
    return'All stats should be no more than 4'
  if strength + charisma + intelligence != 7 :
    return'The character should start with 7 points'
    
  STR = full_dot * strength + empty_dot * (10 - strength)
  INT = full_dot * intelligence + empty_dot * (10 - intelligence)
  CHA = full_dot * charisma + empty_dot * (10 - charisma)
  return character + '\n' + 'STR ' + STR + '\n' + 'INT ' + INT + '\n' + 'CHA ' + CHA

print(create_character('ren', 4, 2, 1))