from openai import OpenAI
import numpy as np
import matplotlib.pyplot as plt
from sympy import sympify, lambdify, Symbol
client = OpenAI(
  base_url = "https://integrate.api.nvidia.com/v1",
  api_key = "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"
)


def plot_function(function_str, x_min=-10, x_max=10, num_points=1000):
  """
  Parsed eine mathematische Funktion und erstellt einen Plot.

  Parameters:
      function_str (str): Die mathematische Funktion als String (z.B. "x**2 + 2*x + 1")
      x_min (float): Minimaler x-Wert für den Plot
      x_max (float): Maximaler x-Wert für den Plot
      num_points (int): Anzahl der Punkte für den Plot
  """
  try:
    # Symbol für die Variable definieren
    x = Symbol('x')

    # String in mathematischen Ausdruck umwandeln
    expr = sympify(function_str)

    # Funktion in numpy-kompatible Form umwandeln
    f = lambdify(x, expr, 'numpy')

    # X-Werte generieren
    x_vals = np.linspace(x_min, x_max, num_points)

    try:
      # Y-Werte berechnen
      y_vals = f(x_vals)

      # Plot erstellen
      plt.figure(figsize=(10, 6))
      plt.plot(x_vals, y_vals, 'b-', label=f'f(x) = {function_str}')
      plt.grid(True)
      plt.axhline(y=0, color='k', linestyle='-', alpha=0.3)
      plt.axvline(x=0, color='k', linestyle='-', alpha=0.3)
      plt.xlabel('x')
      plt.ylabel('y')
      plt.title('Funktionsplot')
      plt.legend()
      plt.show()

    except Exception as e:
      print(f"Fehler beim Berechnen der Funktionswerte: {e}")

  except Exception as e:
    print(f"Fehler beim Parsen der Funktion: {e}")

print("Wählen Sie eine Option:")
print("1. AI nach hilfe fragen")
print("2. Eigene Funktion eingeben")

option = input("1 oder 2:  ")

if option == "1":

  full_response = ""
  question = input("Was für eine Mathematische funktion willst du haben, beschreibe sie: ")

  user_Input = f"""Return ONLY a mathematical function in this exact format:
  f(x) = [function]
  NO explanations. NO LaTeX. NO code. NO text. NO descriptions. NO plots.
  ONLY the function in exactly one line. Use only x as the variable. Do not use any other variables. Do not use the expresion "f(x) =". Do not use the word "function". give me just the right part of the equation.
  use only the character 'x', the operators '+', '-', '*', '/', '**' (for "to the power of") and log(x), sin(x) tan(x), exp(x), cos(x) and brackets '()' und no further symbols. if a function isnt possible print an Errormessage.
  Question: {question}"""

  completion = client.chat.completions.create(
      model="nv-mistralai/mistral-nemo-12b-instruct",
      messages=[{"role":"user","content":user_Input}],
      temperature=0.1,
      top_p=0.7,
      max_tokens=1024,
      stream=True
  )

  for chunk in completion:
    if chunk.choices[0].delta.content is not None:

      full_response += chunk.choices[0].delta.content

  print(full_response)

  user_choice = input("Möchtest du die Funktion geplottet haben? (y/n): ")

  if user_choice == "y":
    plot_function(full_response)

elif option == "2":
  while True:
    function = input("Geben Sie eine mathematische Funktion ein (z.B. 'x**2 + 2*x + 1'): ")
    plot_function(function)
    user_choice = input("Möchtest du eine weitere Funktion eingeben? (y/n): ")
    if user_choice.lower() != 'y':
      break

else:
    print("Ungültige Option. Bitte wählen Sie 1 oder 2.")