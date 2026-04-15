from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.lang import Builder

# Load all KV files
Builder.load_file('login.kv')
Builder.load_file('register.kv')
Builder.load_file('bmi.kv')
Builder.load_file('yoga.kv')
Builder.load_file('medications.kv')
Builder.load_file('tdee.kv')
Builder.load_file('card.kv')


class LoginScreen(Screen):
    def login(self, username, password):
        with open("users.txt", "r") as file:
            users = file.readlines()
            for user in users:
                stored_username, stored_password = user.strip().split(',')
                if stored_username == username and stored_password == password:
                    self.manager.current = 'cards'  # Navigate to cards screen
                    return
        print("Invalid username or password")


class RegisterScreen(Screen):
    def register(self, new_username, new_password):
        with open("users.txt", "a") as file:
            file.write(f"{new_username},{new_password}\n")
        self.manager.current = 'login'


class BMIScreen(Screen):
    def calculate_bmi(self, weight, height):
        try:
            weight = float(weight)
            height = float(height) / 100  # Convert to meters
            bmi = weight / (height ** 2)
            self.ids.bmi_result.text = f"Your BMI is {bmi:.2f}."
            self.ids.exercise_suggestion.text = self.suggest_exercise(bmi)
        except ValueError:
            self.ids.bmi_result.text = "Invalid input!"

    def suggest_exercise(self, bmi):
        if bmi < 18.5:
            return "You are underweight. Suggested exercises: Strength training, Yoga, Pilates."
        elif 18.5 <= bmi < 24.9:
            return "You have normal weight. Suggested exercises: Cardio, Running."
        elif 25 <= bmi < 29.9:
            return "You are overweight. Suggested exercises: Walking, Swimming."
        else:
            return "You are in the obesity category. Suggested exercises: Walking, Aqua aerobics."

    def go_back(self):
        self.manager.current = 'cards'  # Go back to the CardScreen


class YogaScreen(Screen):
    def suggest_exercises(self, systolic, diastolic, heart_rate, fitness_level, glucose, cholesterol):
        suggestions = []

        # Convert inputs to appropriate types
        try:
            systolic = float(systolic)
            diastolic = float(diastolic)
            heart_rate = float(heart_rate)
            glucose = float(glucose)
            cholesterol = float(cholesterol)
        except ValueError:
            suggestions.append("Please enter valid numerical values.")
            self.display_suggestions(suggestions)
            return

        # Suggest exercises based on blood pressure
        if systolic > 140 or diastolic > 90:
            suggestions.append("High blood pressure detected. Try gentle yoga poses like Sukhasana (Easy Pose) or Savasana.")
        elif systolic < 90 or diastolic < 60:
            suggestions.append("Low blood pressure detected. Try invigorating poses like Warrior Pose (Virabhadrasana) or Sun Salutation (Surya Namaskar).")
        else:
            suggestions.append("Normal blood pressure. Well done! Maintain with regular yoga practice such as Vinyasa Flow or Hatha Yoga.")

        # Suggest exercises based on heart rate
        if heart_rate > 100:
            suggestions.append("Elevated heart rate detected. Focus on calming poses like Child’s Pose (Balasana) or Cat-Cow Pose (Marjaryasana-Bitilasana).")
        else:
            suggestions.append("Normal heart rate. Incorporate dynamic poses like Downward Dog (Adho Mukha Svanasana) or Plank Pose (Phalakasana).")

        # Suggest exercises based on glucose levels
        if glucose > 120:
            suggestions.append("High glucose level detected. Focus on moderate exercises like Chair Pose (Utkatasana) or Bridge Pose (Setu Bandhasana).")
        else:
            suggestions.append("Normal glucose level. Continue with a balanced yoga routine including poses like Warrior II (Virabhadrasana II) or Tree Pose (Vrikshasana).")

        # Suggest exercises based on cholesterol levels
        if cholesterol > 240:
            suggestions.append("High cholesterol detected. Incorporate poses like Cobra Pose (Bhujangasana) and Seated Forward Bend (Paschimottanasana) to improve circulation.")
        else:
            suggestions.append("Normal cholesterol level. Keep practicing yoga with poses like Trikonasana (Triangle Pose) and Baddha Konasana (Bound Angle Pose).")

        # Suggest exercises based on fitness level
        if fitness_level == "Beginner":
            suggestions.append("You are a beginner. Start with basic poses like Mountain Pose (Tadasana) and Cat-Cow Pose (Marjaryasana-Bitilasana).")
        elif fitness_level == "Intermediate":
            suggestions.append("For intermediate practitioners, try more challenging poses like Crow Pose (Bakasana) or Warrior III (Virabhadrasana III).")
        else:  # Advanced
            suggestions.append("For advanced practitioners, you can try advanced poses like Headstand (Sirsasana) or Handstand (Adho Mukha Vrksasana).")

        # Display the suggestions
        self.display_suggestions(suggestions)

    def display_suggestions(self, suggestions):
        if hasattr(self.ids, 'exercise_label'):
            self.ids.exercise_label.text = '\n'.join(suggestions)
        else:
            print('\n'.join(suggestions))  # For debugging purposes

    def go_back(self):
        self.manager.current = 'cards'  # Go back to the CardScreen


class MedicationsScreen(Screen):
    def input_symptoms(self, age, systolic, diastolic, heart_rate, glucose, cholesterol):
        suggestions = []

        # Convert inputs to the appropriate types
        try:
            age = int(age)
            systolic = float(systolic)
            diastolic = float(diastolic)
            heart_rate = float(heart_rate)
            glucose = float(glucose)
            cholesterol = float(cholesterol)
        except ValueError:
            suggestions.append("Please enter valid numerical values.")
            self.display_suggestions(suggestions)
            return

        # Example logic for medications based on input
        if systolic > 140 or diastolic > 90:
            suggestions.append("High blood pressure. Consider taking antihypertensive medication.")
        if heart_rate > 100:
            suggestions.append("Consider beta-blockers to manage heart rate.")
        if glucose > 120:
            suggestions.append("High glucose level. Consider medication for high blood sugar.")
        if cholesterol > 240:
            suggestions.append("Consider statins for high cholesterol.")

        # Example logic for exercise suggestions
        exercise_suggestions = []
        if age < 18:
            exercise_suggestions.append("Engage in physical activities like cycling or swimming.")
        elif 18 <= age <= 40:
            exercise_suggestions.append("Try running, cycling, or group fitness classes.")
        elif 41 <= age <= 60:
            exercise_suggestions.append("Consider yoga, brisk walking, or low-impact aerobics.")
        else:  # Age > 60
            exercise_suggestions.append("Gentle yoga, tai chi, or water aerobics.")

        suggestions.append("Suggested Exercises: " + ', '.join(exercise_suggestions))

        # Display the suggestions
        self.display_suggestions(suggestions)

    def display_suggestions(self, suggestions):
        if hasattr(self.ids, 'suggestion_label'):
            self.ids.suggestion_label.text = '\n'.join(suggestions)
        else:
            print('\n'.join(suggestions))  # For debugging purposes

    def go_back(self):
        self.manager.current = 'cards'  # Go back to the CardScreen


class TDEEApp(Screen):
    def calculate_tdee(self):
        try:
            age = int(self.ids.age_input.text)
            weight = float(self.ids.weight_input.text)
            height = float(self.ids.height_input.text)
            activity = self.ids.activity_spinner.text

            bmr = 10 * weight + 6.25 * height - 5 * age + 5  # BMR formula for men

            activity_multiplier = {
                "Sedentary": 1.2,
                "Lightly Active": 1.375,
                "Moderately Active": 1.55,
                "Very Active": 1.725,
                "Extra Active": 1.9,
            }

            tdee = bmr * activity_multiplier.get(activity, 1.2)  # Default to 1.2 if no activity level selected

            self.ids.result_label.text = f"Your TDEE is: {tdee:.2f} kcal/day"
        except ValueError:
            self.ids.result_label.text = "Please enter valid numerical values."

    def go_back(self):
        self.manager.current = 'cards'  # Go back to the CardScreen


class CardScreen(Screen):
    pass  # No additional functionality needed for now


class MyApp(App):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(LoginScreen(name='login'))
        sm.add_widget(RegisterScreen(name='register'))
        sm.add_widget(BMIScreen(name='bmi'))
        sm.add_widget(YogaScreen(name='yoga'))
        sm.add_widget(MedicationsScreen(name='medications'))
        sm.add_widget(TDEEApp(name='tdee'))  # Add TDEE screen
        sm.add_widget(CardScreen(name='cards'))  # Add the new cards screen
        return sm


if __name__ == '__main__':
    MyApp().run()
