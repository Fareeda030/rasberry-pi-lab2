import RPi.GPIO as GPIO
import time

GREEN_LED=17
RED_LED=18

GPIO.setmode(GPIO.BCM)
GPIO.setup(17,GPIO.OUT)
GPIO.setup(18,GPIO.OUT)

def turn_off_leds():
	GPIO.output(17,GPIO.LOW)
	GPIO.output(18,GPIO.LOW)

def quiz():
	print("Welcome to the Python Quiz!")
	print("Answer the following questions(a/b/c/d/e):\n")

	questions=["1)Which of the following is NOT a python data type?\na)int\nb)float\nc)rational\nd)string\ne)bool\n","2)Which of the following is NOT a built-in operation in Python?\na)+\nb)%\nc)abs()\nd)squt()\n","3)In a mixed-type expression involving ints and floats,Python will convert:\na)floats to ints\nb)ints to strings\nc)floats and ints to strings\nd)ints to floats\n","4)The best structure for implementing a multi-way decision in Python is:\na)if\nb)if-else\nc)if-elif-else\nd)try\n","5)what statement can be executed in the body of a loop to cause it to terminate?\na)if\nb)exit\nc)continue\nd)break\n"]
	answers=["c","d","d","c","d"]

	score=0

	for i in range(len(questions)):
		user_answer=input(questions[i]).strip().lower()
		if user_answer==answers[i]:
			print("Correct!\n")
			GPIO.output(17,GPIO.HIGH)
			score+=1
		else:
			print("Incorrect!\n")
			GPIO.output(18,GPIO.HIGH)

		time.sleep(1.5)
		turn_off_leds()
	print("Quiz completed!")
	print(f"You got {score}/{len(questions)} questions correct.")

	GPIO.cleanup()

quiz()
