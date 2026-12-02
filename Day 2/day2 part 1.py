waypoint = "roygbv"
currentWaypointPos = 0
distance = 0


program = "boborroboovbrvbyyvorbbbboyoobrvrovyrrvyryoyrbooyyyvbyyorvyboyovroyvoroyyoyrvbbyyvooybyrvbobrbobvbyrbbbyyyoovyrbryoyrrovbbvybbyobryovybovryobryoyryyyyyvyyyvrbbyyobvyoyvyyyvyybbrrryybrvvbyyrrrybvbybobyyryybyyyorvryobrbryvrorrovvbrorooyrroybyrbobbyrbrbbyybvobyrybyobbbryyorbyobbbbbbvorrbrrrvryvybrybbrrbbrrryoyryorrrbrvrrybrbyorrooborrryobryvybryyroyoybyyoboboryryobvyroybyvyyorryroyyyyyrobryoyvyoovroryoooyyrooobbvyrvyyborbyyyorrorbobbovbroyyyryvbryboyoyyyoovrbrrvbyyrorvrbyyyvoyybryoybbrovyryyvobybryovyrrryyvrrbryyybbyyrroyvroboybyryboyyoryyrbyvbrvbybryboryvybvyyvooyrryyyvvyrbyoyrbyobryvbyoybvbbyrrrybovbbrybrrvybvbvorrooborbbobyrryvyvbbyyvbrbrboyrovbyyrbbryobroyyyobrvyvvyovyryrbrovvyyoyybyooryvobborbvoybyybyoyovrbyryyrrobybbyooryvoyyooyoryryoyoryyyyyrrobyvyoyyorvrobyyrvyoyooyyyrvobyyvrbbovvoyrboybbyyyyrryyorobyyrbrrbbbrrbbvybovrooyryvyoryoybryvryyboovryorobrrvyboyrovbobyyrvrobryvbyryybooorryvybvybvobyrbryrryyrby"
programCursor = 0
program = "r" + program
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