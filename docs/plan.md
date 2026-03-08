A. Programmas apraksts
    Programma saglabās izmaksas json failā. Šīm izmaksām varēs piekļūt, parādīt informāciju ...

B. Datu struktūra
    Viens ieraksts izskatīsies šādi
    ...
    Struktūra ir domāta, lai labāk sakārtotu ierakstus pēc datumiem ...

C.Moduļu plāns
    Projektā būs app.py, storage.py, logic.py, export.py and expenses.json faili.

    app.py- galvenā programma
    storage.py -  JSON failu operācijas
    logic.py - biznesa loģika(filtrēšana, grupēšana, summas)
    export.py- csv eksports
    expense.json- JSON fails ar datiem
    plan.md - fails ar aprakstu
    devlog.md- izstrādes žurnāls
    readme.md - projekta dokumentācija

app.py saturēs funkcijas
    add- funkcija pievienos jaunus ierakstus
    show- funkcija parādīs izdevumus
    exit- funkcija izies no programmas

storage.py saturēs funkcijas:
    save_expenses- kas JSON failu saglabās
    load_expenses- kas JSON failu atvērs

logic.py saturēs funkcijas:
    sum_total- kas aprēķinās summu

export.py saturēs funkcijas
    export_csv, kas eksportēs informāciju uz csv failu

D.Lietotāja scenāriji
Scenāriju piemēri:
    1. Lietotājs palaidīs programmu un izvēlēsies pievienot vēl vienu izdevumu pozīciju. Ievada datumu, kategoriju, summu un aprakstu un pievieno šo informāciju JSON failam.
    2. Lietotājs palaidīs programmu un izvēlēsies kopējās summas funkciju. Programmma apprēķinās kopējo summu izmaksām un parādīs terminālī.
    3. Lietotājs palaidīs programmu un izvēlēsies exportēt informāciju uz csv failu. Mapē tiks ģenerēts csv fails ar informāciju.

E.Robežgadījumi
    Ja expenses.json neeksistē, tad jāizveido jauns tukšs fails ar šo nosaukumu, lai varētu saglabāt ierakstus.

    Ja lietotājs ievada negatīvu summu, tad parādīsies paziņojums, ka izmaksu summa nevar būt negatīva. Programma dos iespēju vēlreiz norādīt summu.

    Ja tiks pievienots tukšs apraksts, tad parādīsies paziņojums, ka ierakss nav korekts. Programma dos iespēju vēlreiz norādīt informāciju.

    Ja datums nebūs pareizā formātā, tad programma iedos kļūdas paziņujumu un dos iespēju ievadīt informāciju atkārtoti.

    Ja saraksts ir tukšs, bet lietotājs izvēlas parādīt, tad jāparāda tukšs saraksts.

    
