from pyscript import display, document #importing from html

# function to compute average
def avg(e):
    # getting input values from html
    num1 = float(document.getElementById("input1").value)
    num2 = float(document.getElementById("input2").value)

    #for average computation
    grade = (num1 + num2)/2

    # rounding off to 2 decimal places
    final = round(grade, 2)

    # checking if passed or failed
    if final >=75:
        message = "Yes!"
    else:
        message = "No:("

    #displays message
    display(f"Average: {final} | Passed? {message}", target="output1")