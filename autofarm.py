import pyautogui
import random
import time

while True:
    mouse = pyautogui.position()
    print ("RAHHHHH", mouse)

    #1. Locate Attack Button
    #attackButton = pyautogui.locateCenterOnScreen("practices/builderBase/attackButton.png", grayscale=False, confidence=0.3)
    #print(attackButton)
    attackX = random.randint(26, 150)
    attackY = random.randint(621, 730)
    attackHover = random.uniform(.2,1)
    print("random XY:", attackX, ",", attackY)
    print("Attack hover:", attackHover)
    pyautogui.moveTo(attackX, attackY, duration = attackHover)
    pyautogui.click()

    sleepTime1=time.sleep(random.uniform(.5,1))
    print("Sleep time:", sleepTime1)

    #2. Locate Find Button
    findX = random.randint(894, 1130)
    findY = random.randint(467, 538)
    findHover = random.uniform(.2,1)
    print("random XY:", findX, ",", findY)
    print("Find hover:", findHover)
    pyautogui.moveTo(findX, findY, duration = findHover)
    pyautogui.click()


    #3. Wait until enemy base found
    print("Finding enemy base.......")
    sleepTime2=time.sleep(random.uniform(5,7))
    print("Base FOUNDDDD")


    #4. Deploy hero
    dragTime = random.uniform (.2,1)
    print("Scrolling...........")
    scollX = random.randint(631, 723)
    scollY = random.randint(397, 407)
    findHover = random.uniform(.2,1)
    print("random XY:", findX, ",", findY)
    print("Find hover:", findHover)
    pyautogui.moveTo(scollX, scollY, duration = findHover)
    pyautogui.click()
    print("SPEEDDD I NEED THISS")
    pyautogui.keyDown('down')
    time.sleep(1)
    pyautogui.keyUp('down')
    pyautogui.drag(-500,-500, duration = dragTime, button="left")

    heroX = random.randint(98, 172)
    heroY = random.randint(644, 700)
    heroHover = random.uniform(.2,1)
    print("random XY:", heroX, ",", heroY)
    print("Hero hover:", heroHover)
    pyautogui.moveTo(heroX, heroY, duration = heroHover)
    pyautogui.click()

    heroDropTime = random.uniform (.2,1)
    def heroLocation1():
        pyautogui.moveTo(425,23, duration = heroDropTime)
    def heroLocation2():
        pyautogui.moveTo(405,398, duration = heroDropTime)
    def heroLocation3():
        pyautogui.moveTo(941,378, duration = heroDropTime)
    def heroLocation4():
        pyautogui.moveTo(923,33, duration = heroDropTime)
    heroChosen = random.choice([heroLocation1, heroLocation2, heroLocation3, heroLocation4])
    heroChosen()
    pyautogui.click()

    print("DONEEE HEROO")
    #5. Deploy baby drags
    babyX = random.randint(215, 299)
    babyY = random.randint(644, 680)
    babyHover = random.uniform(.2,1)
    print("random XY:", babyX, ",", babyY)
    print("Baby hover:", babyHover)
    pyautogui.moveTo(babyX, babyY, duration = babyHover)
    pyautogui.click()

    def babyBomb():
        babyDropTime = random.uniform (.2,1)
        #1
        def babyLocation1():
            pyautogui.moveTo(311,22, duration = babyDropTime)
        def babyLocation2():
            pyautogui.moveTo(282,42, duration = babyDropTime)
        def babyLocation3():
            pyautogui.moveTo(331,18, duration = babyDropTime)
        def babyLocation4():
            pyautogui.moveTo(289,34, duration = babyDropTime)
        #2
        def babyLocation5():
            pyautogui.moveTo(284,318, duration = babyDropTime)
        def babyLocation6():
            pyautogui.moveTo(232,273, duration = babyDropTime)
        def babyLocation7():
            pyautogui.moveTo(434,426, duration = babyDropTime)
        def babyLocation8():
            pyautogui.moveTo(312,340, duration = babyDropTime)
        #3
        def babyLocation9():
            pyautogui.moveTo(887,365, duration = babyDropTime)
        def babyLocation10():
            pyautogui.moveTo(799,434, duration = babyDropTime)
        def babyLocation11():
            pyautogui.moveTo(928,341, duration = babyDropTime)
        def babyLocation12():
            pyautogui.moveTo(854,392, duration = babyDropTime)
        #4
        def babyLocation13():
            pyautogui.moveTo(934,8, duration = babyDropTime)
        def babyLocation14():
            pyautogui.moveTo(953,24, duration = babyDropTime)
        def babyLocation15():
            pyautogui.moveTo(933,20, duration = babyDropTime)
        def babyLocation16():
            pyautogui.moveTo(996,55, duration = babyDropTime)
        #5
        def babyLocation17():
            pyautogui.moveTo(1150,178, duration = babyDropTime)
        def babyLocation18():
            pyautogui.moveTo(606,570, duration = babyDropTime)
        def babyLocation19():
            pyautogui.moveTo(110,185, duration = babyDropTime)
        def babyLocation20():
            pyautogui.moveTo(484,475, duration = babyDropTime)
        #6
        def babyLocation21():
            pyautogui.moveTo(913,482, duration = babyDropTime)
        def babyLocation22():
            pyautogui.moveTo(484,475, duration = babyDropTime)
        def babyLocation23():
            pyautogui.moveTo(1054,245, duration = babyDropTime)
        def babyLocation24():
            pyautogui.moveTo(220,268, duration = babyDropTime)

        babyChosen1 = random.choice([babyLocation1, babyLocation2, babyLocation3, babyLocation4])
        babyChosen1()
        pyautogui.click()
        babyChosen2 = random.choice([babyLocation5, babyLocation6, babyLocation7, babyLocation8])
        babyChosen2()
        pyautogui.click()
        babyChosen3 = random.choice([babyLocation9, babyLocation10, babyLocation11, babyLocation12])
        babyChosen3()
        pyautogui.click()
        babyChosen4 = random.choice([babyLocation13, babyLocation14, babyLocation15, babyLocation16])
        babyChosen4()
        pyautogui.click()
        babyChosen5 = random.choice([babyLocation17, babyLocation18, babyLocation19, babyLocation20])
        babyChosen5()
        pyautogui.click()
        babyChosen6 = random.choice([babyLocation21, babyLocation22, babyLocation23, babyLocation24])
        babyChosen6()
        pyautogui.click()
    babyBomb()
    time.sleep(10)

    #6. Know if next base or lost
    """
    seventh = pyautogui.locateOnScreen('practices\builderBase\7babyDragon.PNG', grayscale=False, confidence = 0.6) or pyautogui.locateOnScreen('practices\builderBase\7babyDragon.PNG', grayscale=True, confidence = 0.6)
    bool(seventh)
    returnHome = pyautogui.locateOnScreen('practices\builderBase\returnHome.PNG', confidence = 0.6)
    bool(returnHome)

    while seventh & returnHome is False:
        time.sleep(2)
    #7. Drop alive troops
    if seventh is True:
        baby7X = random.randint(865, 947)
        baby7Y = random.randint(664, 710)
        print("baby7 found!!!!!!!")
        baby7Hover = random.uniform(.2,1)
        print("random XY:", baby7X, ",", baby7Y)
        print("Baby7 hover:", baby7Hover)
        pyautogui.moveTo(baby7X, baby7Y, duration = baby7Hover)
        pyautogui.click()
        babyBomb()
    #8. Exit
    if returnHome is True:
        returnX = random.randint(607, 755)
        returnY = random.randint(622, 675)
        print("YESSSSSSSSS")
        returnHover = random.uniform(.2,1)
        print("random XY:", returnHover, ",", returnHover)
        print("Return hover:", returnHover)
        pyautogui.moveTo(returnX, returnY, duration = returnHover)
        pyautogui.click()
        time.sleep(3)
    """
    # Tell PyAutoGUI NOT to raise an exception if an image is not found
    pyautogui.useImageNotFoundException(False)

    def check_screen():
        seventh = (
            pyautogui.locateOnScreen('practices\\builderBase\\7babyDragon.PNG', grayscale=False, confidence=0.9)
            or pyautogui.locateOnScreen('practices\\builderBase\\7babyDragon.PNG', grayscale=True, confidence=0.9)
        )
        returnHome = pyautogui.locateOnScreen('practices\\builderBase\\returnHome.PNG', confidence=0.9)
        return seventh, returnHome

    # --- FIRST BATTLE ---
    print("Waiting for first battle to end...")
    while True:
        seventh, returnHome = check_screen()
        
        if seventh:
            
            scollX = random.randint(631, 723)
            scollY = random.randint(397, 407)
            findHover = random.uniform(1,2)
            print("random XY:", findX, ",", findY)
            print("Find hover:", findHover)
            pyautogui.moveTo(scollX, scollY, duration = findHover)
            pyautogui.click()
            print("SPEEDDD I NEED THISS")
            pyautogui.keyDown('down')
            time.sleep(1)
            pyautogui.keyUp('down')
            pyautogui.drag(-500,-500, duration = dragTime, button="left")
            time.sleep(1)
            heroX = random.randint(98, 172)
            heroY = random.randint(644, 700)
            heroHover = random.uniform(.2,1)
            print("random XY:", heroX, ",", heroY)
            print("Hero hover:", heroHover)
            pyautogui.moveTo(heroX, heroY, duration = heroHover)
            pyautogui.click()


            heroDropTime = random.uniform (.2,1)
            def heroLocation1():
                pyautogui.moveTo(425,23, duration = heroDropTime)
            def heroLocation2():
                pyautogui.moveTo(405,398, duration = heroDropTime)
            def heroLocation3():
                pyautogui.moveTo(941,378, duration = heroDropTime)
            def heroLocation4():
                pyautogui.moveTo(923,33, duration = heroDropTime)
            heroChosen = random.choice([heroLocation1, heroLocation2, heroLocation3, heroLocation4])
            heroChosen()
            pyautogui.click()

            print("Baby 7 found! Dropping troops...")
            baby7X = random.randint(865, 947)
            baby7Y = random.randint(664, 690)
            baby7Hover = random.uniform(0.2, 1)
            pyautogui.moveTo(baby7X, baby7Y, duration=baby7Hover)
            pyautogui.click()
            babyBomb()  # troops deployed
            break  # exit first wait loop
        
        if returnHome:
            print("First battle already ended? Returning home...")
            break
        
        time.sleep(2)

    # --- SECOND BATTLE / WAIT FOR RETURN HOME ---
    print("Waiting for battle to fully end (return home)...")
    while True:
        returnHome = pyautogui.locateOnScreen('practices\\builderBase\\returnHome.PNG', confidence=0.6)
        
        if returnHome:
            print("Battle fully ended! Returning home...")
            returnX = random.randint(607, 755)
            returnY = random.randint(622, 675)
            returnHover = random.uniform(0.2, 1)
            pyautogui.moveTo(returnX, returnY, duration=returnHover)
            pyautogui.click()
            time.sleep(3)
            break  # exit loop, ready for next step
        
        time.sleep(2)

    print("Ready for next step!")


    #9. Drag up and collect loot
    dragTime = random.uniform (1,3)
    print("Scrolling...........")
    pyautogui.click()
    pyautogui.keyDown('down')
    time.sleep(1)
    pyautogui.keyUp('down')

    lootX = random.randint(853, 872)
    lootY = random.randint(31, 43)
    print("YESSSSSSSSS")
    lootHover = random.uniform(.2,1)
    print("random XY:", lootX, ",", lootY)
    print("Return hover:", lootHover)
    pyautogui.moveTo(lootX, lootY, duration = lootHover)
    pyautogui.click()

    time.sleep(0.5)

    loot2X = random.randint(935, 1077)
    loot2Y = random.randint(621, 672)
    print("YESSSSSSSSS")
    lootHover = random.uniform(.2,1)
    print("random XY:", lootX, ",", lootY)
    print("Return hover:", lootHover)
    pyautogui.moveTo(loot2X, loot2Y, duration = lootHover)
    pyautogui.click()

    time.sleep(0.5)

    loot3X = random.randint(1132, 1153)
    loot3Y = random.randint(62, 89)
    print("YESSSSSSSSS")
    lootHover = random.uniform(.2,1)
    print("random XY:", lootX, ",", lootY)
    print("Return hover:", lootHover)
    pyautogui.moveTo(loot3X, loot3Y, duration = lootHover)
    pyautogui.click()
    print("DID IT END????!!IRJOAF")
    time.sleep(2)