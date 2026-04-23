def óraperc(óra, perc):
    return str(óra) + ' óra ' + str(perc) + ' perc'

for i in range(3):
    cim=input("Add meg egy film címét:")
    perc=int(input("Hány perces a film?"))
    print( "A(z)",cim,óraperc(óra=perc // 60, perc=perc % 60), "hosszú")
