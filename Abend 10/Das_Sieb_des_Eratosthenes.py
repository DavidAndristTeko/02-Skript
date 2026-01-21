def sieb(maximalwert):
    """
    Docstring for sieb
    
    :param maximalwert: Wert bis zu dem die Funktion Primzahlen ermitteln soll
    """

    zahlenkette = []                        #Liste in der alle Zahlen zwischen 2 und dem Maximalwert hinterlegt werden
    multiplikation = 2                      #Wird später genutzt um zu prüfen ob das vielfache einer Zahl in der Liste vorhandne ist
    keine_primzahl = []                     #Liste in der alle Zahlen, die keine Primzahlen sind, gesammelt werden

    for i in range(2, maximalwert+1):       #Liste "zahlenkette" wird mit allen Zahlen zwischen 2 und dem Maximalwert befüllt
        zahlenkette.append(i)

    for i in zahlenkette:                                       #Geht alle Zahlen durch

        while True:                                             #Endlose Schleife
            if i * multiplikation in zahlenkette:               #Prüft ob das vielfache einer Zahl in der Liste vorhanden ist
                if i * multiplikation not in keine_primzahl:    #Prüft ob das vielfache einer Zahl bereits in der Liste von nicht-Primzahlen vorhanden ist
                    keine_primzahl.append(i * multiplikation)   #Falls das vielfache einer Zahl nicht bereits vorhanden ist, wird es der nicht-Primzahlen liste hinzugefügt
                multiplikation += 1                             #Zahl um die multipliziert wird, wird um 1 erhöht
            else:
                multiplikation = 2                              #Sobald das vielfache einer Zahl nicht mehr in der Liste zu finden ist, wird die Variable für Multiplikation zurück auf 2 gesetzt, damit man beim nächsten Durchlauf wieder bei 2 anfängt
                break                                           #Schleife wird beendet
                
    for i in reversed(zahlenkette):         #Rückwärts durch liste iterieren
        if i in keine_primzahl:             #Prüft ob Wert in der nicht-Primzahlen liste ist
            zahlenkette.pop(i-2)            # Wert wird gelöscht. Da man rückwärts durch die Liste iteriert, beeinflusst dies den Index nicht. Also nach zahlenkette.pop(120-2), ist der Wert 119 immer noch am Index 117. Wenn ich vorwärts iterieren würde, käme es zu zahlenkette.pop(8) und der Wert 119 hätte dann den Index 116.

    return zahlenkette

eingabe_korrekt = False         

while True:                                                                 #Endlosschleife
    try:                                                                    #Try prüft ob der folgende Code ausgeführt werden kann
        maximalwert = int(input("Bitte geben Sie den Maximalwert ein: "))   #Wenn die Eingabe nicht zu int konvertiert werden kann, ist die Eingabe falsch
    except:                                                                 #Except gibt an, was passieren soll, wenn der Code enthalten in "Try" nicht ausgeführt werden kann.
        print("Nur Ganzzahlen höher als 2 sind erlaubt")                    #Gibt Fehlermeldung aus, wenn Eingabe nicht zu int konvertiert werden kann
        continue
    
    if maximalwert >= 3:                                            #Prüft ob Maximalwert im erlaubten Bereich ist
        break                                                       #Beendet Endlosschleife
    else:
        print("Nur Ganzzahlen höher als 2 sind erlaubt")            #Gibt Fehlermeldung aus

primzahlen = sieb(maximalwert)                                      #Führt Funktion "sieb" aus, mit Eingabe vom User als Parameter

print("Ihre primzahlen lauten: ", primzahlen)                       #Gibt dem user die enthaltenen Primzahlen aus

