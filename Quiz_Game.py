# Welcome to my Game!
import time
print("   !!!!--##WELCOME TO QUIZZI##--!!!!   ")
print()
a=input("  Do you want to play this quiz ? (yes/no) : ")
if a.lower()=="no":
    print("OKAY! Have a Good Day..")
    quit()
print()
print("# CATEGORY #")
print("1. Computers")
print("2. General Knowledge")
print("3. Science and Health")
print("4. Solar System Quiz ")

print()
ent=int(input("Enter the number of the category you wish to play - "))
print()

if ent==1:
        print("**MARKING SCHEME**")
        print(" '+4' for all correct answer")
        print(" '-1' for all incorrect answers")
        time.sleep(3)
        print(" ! In this section you must type the answer !")
        sum=0
        print()
        print("Q1)")
        m=input("Who developed Python ? ")
        if m.lower()=="guido van rossum":
                print("**CORRECT**")
                sum+=4
        else:
                print("OPPS! Your Answer Is 'WRONG' ")
                sum-=1
        print()
        print("Q2)")
        m=input("Which symbol is used to write comment in Python ? ")
        if m=="#":
                print("**CORRECT**")
                sum+=4
        else:
                print("OPPS! Your Answer Is 'WRONG' ")
                sum-=1
        print()
        print("Q3)")
        m=input("What is the full form of AI ? ")
        if m.lower()=="artificial intelligence":
                print("**CORRECT**")
                sum+=4
        else:
                print("OPPS! Your Answer Is 'WRONG' ")
                sum-=1
        print()
        print("Your total score is "+str(sum))
        print("---THANK YOU FOR PARTICIPATING---")

elif ent==2:
        print("**MARKING SCHEME**")
        print(" '+4' for all correct answer")
        print(" '-1' for all incorrect answers")
        time.sleep(3)
        print("..Each question has 3 options..")
        print("..you must write option number as your answer..")
        time.sleep(1.75)
        sum=0
        print()
        print("Q1)")
        print("What is boling point of water ? ")
        print("1) 373.15 K")
        print("2) 273.15 K")
        print("3) 100 k")
        time.sleep(0.75)
        m=int(input("Enter your answer: "))
        if m==1:
                print("**CORRECT**")
                sum+=4
        else:
                print("OPPS! Your Answer Is 'WRONG' ")
                print("Correct answer is: '373.15 k' ")
                sum-=1
        print()
        print("Q2)")
        print("What is the collective name given to England, Scotland, Wales and Northern Ireland? ")
        time.sleep(1.25)
        print("1) Great Britain")
        print("2) The British Isles")
        print("3) The United Kingdom")
        time.sleep(0.75)
        n=int(input("Enter your answer: "))
        if n==1:
                print("**CORRECT**")
                sum+=4
        else:
                print("OPPS! Your Answer Is 'WRONG' ")
                print("Correct answer is: 'Great Britain'")
                sum-=1
        print()
        print("Q3)")
        print("What is the smallest country in the world? ")
        time.sleep(1.25)
        print("1) Russia")
        print("2) Maldives")
        print("3) Vatican city")
        time.sleep(0.75)
        o=int(input("Enter your answer: "))
        if o==3:
                print("**CORRECT**")
                sum+=4
        else:
                print("OPPS! Your Answer Is 'WRONG' ")
                print("Correct answer is: 'Vatican City'")
                sum-=1
        print()
        print("Q4)")
        print("Who painted the 'Mona Lisa'? ")
        print("1) Michelangelo")
        print("2) Leonardo da Vinci")
        print("3) Raphael")
        time.sleep(0.75)
        o=int(input("Enter your answer: "))
        if o==2:
                print("**CORRECT**")
                sum+=4
        else:
                print("OPPS! Your Answer Is 'WRONG' ")
                print("Correct answer is: 'Leonardo da Vinci'")
                sum-=1
        
        print()
        print("Q5)")
        print("Who was the first female IPS officer in India? ")
        time.sleep(1.25)
        print("1) Indira Gandhi")
        print("2) Sarojini Naidu")
        print("3) Kiran Bedi")
        time.sleep(0.75)
        o=int(input("Enter your answer: "))
        if o==3:
                print("**CORRECT**")
                sum+=4
        else:
                print("OPPS! Your Answer Is 'WRONG' ")
                print("Correct answer is: 'Kiran Bedi..'")
                sum-=1
        print()
        print("Q6)")
        print("Who is known as father of Indian Constitution? ")
        time.sleep(1.25)
        print("1) Mahatma Gandhi")
        print("2) Jawaharlal Nehru")
        print("3) Dr. B.R. Ambedkar")
        time.sleep(0.75)
        o=int(input("Enter your answer: "))
        if o==3:
                print("**CORRECT**")
                sum+=4
        else:
                print("OPPS! Your Answer Is 'WRONG' ")
                print("Correct answer is: 'Dr. B.R. Ambedkar'")
                sum-=1
        print()
        print("Q7)")
        print("Which is the second most spoken language in India?  ")
        time.sleep(1.25)
        print("1) Tamil")
        print("2) Bengali")
        print("3) Urdu")
        time.sleep(0.75)
        o=int(input("Enter your answer: "))
        if o==2:
                print("**CORRECT**")
                sum+=4
        else:
                print("OPPS! Your Answer Is 'WRONG' ")
                print("Correct answer is: 'Bengali'")
                sum-=1
        print()
        print("Q8)")
        print("Who is current Vice President of India? ")
        time.sleep(1.25)
        print("1) Jagdeep Dhankar")
        print("2) Droupadi Murmu")
        print("3) Pratibha Patil ")
        time.sleep(0.75)
        o=int(input("Enter your answer: "))
        if o==1:
                print("**CORRECT**")
                sum+=4
        else:
                print("OPPS! Your Answer Is 'WRONG' ")
                print("Correct answer is: 'Jagdeep Dhankar'")
                sum-=1
        print()
        print("Q9)")
        print("World War || was fought between: ")
        time.sleep(1.25)
        print("1) 1939-1945")
        print("2) 1914-1918")
        print("3) 1920-1925")
        time.sleep(0.75)
        o=int(input("Enter your answer: "))
        if o==1:
                print("**CORRECT**")
                sum+=4
        else:
                print("OPPS! Your Answer Is 'WRONG' ")
                print("Correct answer is: '1939-1945'")
                sum-=1
        print()
        print("Q10)")
        print("The first city on which atom bomb was dropped : ")
        time.sleep(1.25)
        print("1) Japan")
        print("2) Nagasaki ")
        print("3) Hiroshima")
        time.sleep(0.75)
        o=int(input("Enter your answer: "))
        if o==3:
                print("**CORRECT**")
                sum+=4
        else:
                print("OPPS! Your Answer Is 'WRONG' ")
                print("Correct answer is: 'Hiroshima'")
                sum-=1
        print()
        print("Your total score is "+str(sum)+"/40")
        print("---THANK YOU FOR PARTICIPATING---")

elif ent==3:
        print("**MARKING SCHEME**")
        print(" '+4' for all correct answer")
        print(" '-1' for all incorrect answers")
        time.sleep(3)
        print("..Each question has 3 options..")
        print("..you must write option number as your answer..")
        sum=0
        print()
        print("Q1)")
        print("What is the largest organ in human body ? ")
        time.sleep(1.25)
        print("1) Skin")
        print("2) Liver")
        print("3) Brain")
        time.sleep(0.75)
        m=int(input("Enter your answer: "))
        if m==1:
                print("**CORRECT**")
                sum+=4
        else:
                print("OPPS! Your Answer Is 'WRONG' ")
                print("Correct answer is: 'Skin'")
                sum-=1
        print()
        print("Q2)")
        print("Which of the following is called scavenger ? ")
        time.sleep(1.25)
        print("1) Eagle")
        print("2) Humans")
        print("3) Cow")
        time.sleep(0.75)
        m=int(input("Enter your answer: "))
        if m==1:
                print("**CORRECT**")
                sum+=4
        else:
                print("OPPS! Your Answer Is 'WRONG' ")
                print("Correct answer is: 'Eagle'")
                sum-=1
        print()
        print("Q3)")
        print(" Deficiency of which mineral causes goiter ? ")
        time.sleep(1.25)
        print("1) Iodine")
        print("2) Calcium")
        print("3) Iron")
        time.sleep(0.75)
        m=int(input("Enter your answer: "))
        if m==1:
                print("**CORRECT**")
                sum+=4
        else:
                print("OPPS! Your Answer Is 'WRONG' ")
                print("Correct answer is : 'Iodine'")
                sum-=1
        print()
        print("Q4)")
        print("When moon appears to block the sun, as seen from earth what is the event called ? ")
        time.sleep(1.25)
        print("1) Lunar Eclipse")
        print("2) Solar Eclipse")
        print("3) Partial Lunar Eclipse")
        time.sleep(0.75)
        m=int(input("Enter your answer: "))
        if m==2:
                print("**CORRECT**")
                sum+=4
        else:
                print("OPPS! Your Answer Is 'WRONG' ")
                print("Correct answer is : 'Solar Eclipse'")
                sum-=1
        print()
        print("Q5)")
        print("What is not found in the Shark ? ")
        time.sleep(1.25)
        print("1) Fins")
        print("2) Bones")
        print("3) Teeth")
        time.sleep(0.75)
        m=int(input("Enter your answer: "))
        if m==2:
                print("**CORRECT**")
                sum+=4
        else:
                print("OPPS! Your Answer Is 'WRONG' ")
                print("Correct answer is: 'Bones'")
                sum-=1
        print()
        print("Q6)")
        print("Who is recognized as father of physics ")
        time.sleep(1.25)
        print("1) Aristotle")
        print("2) Archimedes")
        print("3) Galileo Galilei")
        time.sleep(0.75)
        m=int(input("Enter your answer: "))
        if m==3:
                print("**CORRECT**")
                sum+=4
        else:
                print("OPPS! Your Answer Is 'WRONG' ")
                print("Correct answer is: 'Galileo Galilei' ")
                sum-=1
        print()
        print("Q7)")
        print("Identical twins have identical fingerprints? ")
        time.sleep(1.25)
        print("1) True")
        print("2) False")
        print("3) None of the these")
        time.sleep(0.75)
        m=int(input("Enter your answer: "))
        if m==2:
                print("**CORRECT**")
                sum+=4
        else:
                print("OPPS! Your Answer Is 'WRONG' ")
                print("Correct answer is: False")
                print()
                sum-=1
        print("Q8)")
        print("Which human organ can regenerate itself? ")
        time.sleep(1.25)
        print("1) Kidney")
        print("2) Heart")
        print("3) Liver")
        time.sleep(0.75)
        m=int(input("Enter your answer: "))
        if m==3:
                print("**CORRECT**")
                sum+=4
        else:
                print("OPPS! Your Answer Is 'WRONG' ")
                print("Correct answer is: 'Liver'")
                print()
                sum-=1
        print()
        print("Q9)")
        print("A frame work which gives shape to our body ? ")
        time.sleep(1.25)
        print("1) Heart")
        print("2) Muscles")
        print("3) Skeleton")
        time.sleep(0.75)
        m=int(input("Enter your answer: "))
        if m==3:
                print("**CORRECT**")
                sum+=4
        else:
                print("OPPS! Your Answer Is 'WRONG' ")
                print("Correct answer is: 'Skeleton'")
                sum-=1
        print()
        print("Q10)")
        print("The plant which traps and feeds on insects is: ")
        time.sleep(1.25)
        print("1) China Rose")
        print("2) Pitcher Plant")
        print("3) Rose")
        time.sleep(0.75)
        m=int(input("Enter your answer: "))
        if m==2:
                print("**CORRECT**")
                sum+=4
        else:
                print("OPPS! Your Answer Is 'WRONG' ")
                print("Correct answer is: 'Pitcher Plant'")
                sum-=1
        print()
        print("Your total score is "+str(sum)+"/40")
        print("---THANK YOU FOR PARTICIPATING---")


elif ent==4:
        print("**MARKING SCHEME**")
        print(" '+4' for all correct answer")
        print(" '-1' for all incorrect answers")
        time.sleep(3)
        print("..Each question has 3 options..")
        print("..you must write option number as your answer..")
        sum=0
        print()
        print("Q1)")
        print("Which is the hottest planet in the solar system ? ")
        time.sleep(1.25)
        print("1) Mercury")
        print("2) Venus")
        print("3) Earth")
        time.sleep(0.75)
        m=int(input("Enter your answer: "))
        if m==2:
                print("**CORRECT**")
                sum+=4
        else:
                print("OPPS! Your Answer Is 'WRONG' ")
                print("Correct answer is: 'Venus'")
                sum-=1
        print()
        print("Q2)")
        print("Which gases form '98%' of the sun ? ")
        time.sleep(1.25)
        print("1) Hydrogen, Helium")
        print("2) Helium, Methane")
        print("3) Nitrogen, Hydrogen")
        time.sleep(0.75)
        m=int(input("Enter your answer: "))
        if m==1:
                print("**CORRECT**")
                sum+=4
        else:
                print("OPPS! Your Answer Is 'WRONG' ")
                print("Correct answer is: 'Hydrogen, Helium'")
                sum-=1
        print()
        print("Q3)")
        print("How big is mars ? ")
        time.sleep(1.25)
        print("1) Similar size to Earth")
        print("2) Half the size of Earth")
        print("3) Twice the size of Earth")
        time.sleep(0.75)
        m=int(input("Enter your answer: "))
        if m==2:
                print("**CORRECT**")
                sum+=4
        else:
                print("OPPS! Your Answer Is 'WRONG' ")
                print("Correct answer is: 'Half the size of Earth'")
                sum-=1
        print()
        print("Q4)")
        print("How many moons does Mars have ?")
        time.sleep(1.25)
        print("1) 0")
        print("2) 1")
        print("3) 2")
        time.sleep(0.75)
        m=int(input("Enter your answer: "))
        if m==3:
                print("**CORRECT**")
                sum+=4
        else:
                print("OPPS! Your Answer Is 'WRONG' ")
                print("Correct answer is: '2 Moons'")
                sum-=1
        print()
        print("Q5)")
        print("Which planet is named after the Roman God of the Sea? ")
        time.sleep(1.25)
        print("1) Neptune")
        print("2) Jupiter")
        print("3) Venus")
        time.sleep(0.75)
        m=int(input("Enter your answer: "))
        if m==1:
                print("**CORRECT**")
                sum+=4
        else:
                print("OPPS! Your Answer Is 'WRONG' ")
                print("Correct answer is: 'Neptune'")
                sum-=1
        print()
        print("Q6)")
        print("I have 27 planets. What planet am I? ")
        time.sleep(1.25)
        print("1) Uranus")
        print("2) Jupiter")
        print("3) Saturn")
        time.sleep(0.75)
        m=int(input("Enter your answer: "))
        if m==1:
                print("**CORRECT**")
                sum+=4
        else:
                print("OPPS! Your Answer Is 'WRONG' ")
                print("Correct answer is: 'Uranus'")
                sum-=1
        print()
        print("Q7)")
        print("What planet has the shortest day ? ")
        time.sleep(1.25)
        print("1) Mercury")
        print("2) Jupiter")
        print("3) Neptune")
        time.sleep(0.75)
        m=int(input("Enter your answer: "))
        if m==2:
                print("**CORRECT**")
                sum+=4
        else:
                print("OPPS! Your Answer Is 'WRONG' ")
                print("Correct answer is: 'Jupiter'")
                sum-=1
        print("Q8)")
        print("What planet has the longest day ? ")
        time.sleep(1.25)
        print("1) Neptune")
        print("2) Jupiter")
        print("3) Venus")
        time.sleep(0.75)
        m=int(input("Enter your answer: "))
        if m==3:
                print("**CORRECT**")
                sum+=4
        else:
                print("OPPS! Your Answer Is 'WRONG' ")
                print("Correct answer is: 'Venus'")
                sum-=1
        print("Q9)")
        print("What planet is known as 'green planet' ? ")
        time.sleep(1.25)
        print("1) Uranus")
        print("2) Earth")
        print("3) Neptune")
        time.sleep(0.75)
        m=int(input("Enter your answer: "))
        if m==1:
                print("**CORRECT**")
                sum+=4
        else:
                print("OPPS! Your Answer Is 'WRONG' ")
                print("Correct answer is: 'Uranus'")
                sum-=1
        print("Q10)")
        print("The Halley's Comet is seen after every ? ")
        time.sleep(1.25)
        print("1) 76 months")
        print("2) 56 years")
        print("3) 76 years")
        time.sleep(0.75)
        m=int(input("Enter your answer: "))
        if m==3:
                print("**CORRECT**")
                sum+=4
        else:
                print("OPPS! Your Answer Is 'WRONG' ")
                print("Correct answer is: '76 years'..")
                sum-=1
        print()
        print("Your total score is "+str(sum)+"/40")
        print("---THANK YOU FOR PARTICIPATING---")

else:
        print(" !!! Sorry we don't have any such category !!! ")

































































