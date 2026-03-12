def spellNumber(number):
  zero = "0"

  oneGenre = "un"
  tweentyOneGenre = "veintiún"

  genre = [ "un", "dos", "tres", "cuatro", "cinco", "seis", "siete", "ocho", "nueve" ]
  digits = [ "uno", "dos", "tres", "cuatro", "cinco", "seis", "siete", "ocho", "nueve" ]

  tensLink = [ "diez", "once", "doce", "trece", "catorce", "quince", "dieciséis", "diecisiete", "dieciocho", "diecinueve", "veinte", "veintiuno", "veintidós", "veintitrés", "veinticuatro", "veinticinco", "veintiséis", "veintisiete", "veintiocho", "veintinueve" ]

  tensLinkGenre = [ "diez", "once", "doce", "trece", "catorce", "quince", "dieciséis", "diecisiete", "dieciocho", "diecinueve", "veinte", "veintiún", "veintidós", "veintitrés", "veinticuatro", "veinticinco", "veintiséis", "veintisiete", "veintiocho", "veintinueve" ]

  tens = [ "diez", "veinte", "treinta", "cuarenta", "cincuenta", "sesenta", "setenta", "ochenta", "noventa" ]

  hundredsLink = [ "ciento", "doscientos", "trescientos", "cuatrocientos", "quinientos", "seiscientos", "setecientos", "ochocientos", "novecientos" ]

  hundreds = [ "cien", "doscientos", "trescientos", "cuatrocientos", "quinientos", "seiscientos", "setecientos", "ochocientos", "novecientos" ]

  altenateDelimiter = "mil"
  ascendentDelimiters = [ "millón", "billón", "trillón", "cuatrillón", 'quintillón', "sextillón", "septillón", "octillón", "nonillón", "decillón" ]
  pluralAscedentDelimiters = [ "millones", "billones", "trillones", "cuatrillones", "quintillones", "sextillones", "septillones", "octillones", "nonillones", "decillones" ]

  output = ""

  # Paddear el string para que siempre haya una cantidad de digitos multiplo de 3
  strd = str(number)

  # Soportar hasta 60 digitos (decillones)
  if (len(strd) > 60):
    return ""

  aim = int((len(strd) - 1) / 3) * 3 + 3
  strd = strd.rjust(aim, "0")

  delimiterCounter = 0
  cycles = 0
  steps = 3

  i = 0;

  if number == 0: return zero

  for i in range(len(strd), 0, -steps):
    cycles += 1
    current = strd[max(0, i - steps):i]
    temp = ""

    rightDigit = int(current[-3])
    middleDigit = int(current[-2])
    leftDigit = int(current[-1])

    # Verificar que el numero sea plano de centenas (100 200 300 400 500 600...)
    isSecondDegreePlain = leftDigit == 0 and middleDigit == 0
    if rightDigit != 0 and isSecondDegreePlain:
      temp += " " + hundreds[rightDigit - 1]

    # Si no lo es y el digito es diferente de 0 linkearlo con las decenas
    if rightDigit != 0 and not isSecondDegreePlain:
      temp += " " + hundredsLink[rightDigit - 1]

    # Verficar si es plano en las decenas (120, 130, 320, 540, 790, 980, ...)
    isFirstDegreePlain = leftDigit == 0
    if middleDigit != 0 and isFirstDegreePlain:
      temp += " " + tens[middleDigit - 1]
    
    # Si no es plano en las decenas linkearlo con los unidades
    if (not isFirstDegreePlain):
      hasGenre = cycles > 1 and leftDigit == 1

      # Linkeo para los números entre 10-29 donde se juntan las palabras
      if middleDigit != 0 and middleDigit < 3:
        pair = int(current[-2] + current[-1])
        index = pair - 10

        final = tensLink[index] if not hasGenre else tensLinkGenre[index]
        temp += " " + final

      # Linkeo en el que se usa el "y" con palabras separadas (30-99)
      if middleDigit != 0 and middleDigit >= 3:
        final = digits[leftDigit - 1] if not hasGenre else genre[leftDigit - 1]
        temp += " " + tens[middleDigit - 1] + " y " + final

      # Si no habia decenas entonces colocar las unidades directamente sin linkeo
      if middleDigit == 0:
        # Evitar colocar el "uno" antes de palabra "mil"
        if cycles % 2 == 1 or leftDigit != 1:
          index = leftDigit - 1
          temp += " "
          
          if hasGenre:
            temp += genre[index]
          else:
            temp += digits[index]

    if current != "000" and cycles != 1:
      source = ascendentDelimiters if leftDigit == 1 else pluralAscedentDelimiters

      if cycles % 2 == 0:
        temp += " " + altenateDelimiter;
      else:
        temp += " " + source[delimiterCounter]
      
    if cycles % 2 == 1 and cycles != 1:
        delimiterCounter += 1

    output = temp + output;

  return output.strip()

n = 123_393_666_312
print(spellNumber(n), n)
