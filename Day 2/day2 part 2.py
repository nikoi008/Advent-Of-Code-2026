waypoint = "roygbv"
currentWaypointPos = 0
distance = 0


program = "boborroboovbrvbyyvorbbbboyoobrvrovyrrvyryoyrbooyyyvbyyorvyboyovroyvoroyyoyrvbbyyvooybyrvbobrbobvbyrbbbyyyoovyrbryoyrrovbbvybbyobryovybovryobryoyryyyyyvyyyvrbbyyobvyoyvyyyvyybbrrryybrvvbyyrrrybvbybobyyryybyyyorvryobrbryvrorrovvbrorooyrroybyrbobbyrbrbbyybvobyrybyobbbryyorbyobbbbbbvorrbrrrvryvybrybbrrbbrrryoyryorrrbrvrrybrbyorrooborrryobryvybryyroyoybyyoboboryryobvyroybyvyyorryroyyyyyrobryoyvyoovroryoooyyrooobbvyrvyyborbyyyorrorbobbovbroyyyryvbryboyoyyyoovrbrrvbyyrorvrbyyyvoyybryoybbrovyryyvobybryovyrrryyvrrbryyybbyyrroyvroboybyryboyyoryyrbyvbrvbybryboryvybvyyvooyrryyyvvyrbyoyrbyobryvbyoybvbbyrrrybovbbrybrrvybvbvorrooborbbobyrryvyvbbyyvbrbrboyrovbyyrbbryobroyyyobrvyvvyovyryrbrovvyyoyybyooryvobborbvoybyybyoyovrbyryyrrobybbyooryvoyyooyoryryoyoryyyyyrrobyvyoyyorvrobyyrvyoyooyyyrvobyyvrbbovvoyrboybbyyyyrryyorobyyrbrrbbbrrbbvybovrooyryvyoryoybryvryyboovryorobrrvyboyrovbobyyrvrobryvbyryybooorryvybvybvobyrbryrryyrby"
totR = program.count('r')
totO = program.count('o')
totY = program.count('y')
totG = program.count('g')
totB = program.count('b')
totV = program.count('v')
totals = [totR,totV,totB,totG,totY,totO]
totalsLut = ['r','v','b','g','y','o']
newP = "r"
while(1):
    for i in range(len(totals)):
        for j in range(totals[i]):
            newP += totalsLut[i]
    break
programCursor = 0
#program = "r" + program
program = newP

while programCursor < len(program) - 1:
    #print(f"going from {program[programCursor]} to {program[programCursor + 1]}")
    distanceMoved = 0
    distanceMoved = waypoint.index(program[programCursor + 1]) - waypoint.index(program[programCursor])
    #print(distanceMoved)
    
    programCursor += 1
    if distanceMoved == 0:
        distanceMoved = 6
    if distanceMoved < 0:
         distanceMoved += 6
    distance += distanceMoved
    
    #print(distance)
print(distance)
