from pyscript import document

def compute_average(event):
    score1 = float(document.getElementById("score1").value)
    score2 = float(document.getElementById("score2").value)
    average = (score1 + score2) / 2

    avg_span = document.getElementById("average")
    result_span = document.getElementById("result")

    avg_span.innerText = str(round(average, 2))

    if average >= 75:
        result_span.innerText = "Yes"
        result_span.className = "pass"
    else:
        result_span.innerText = "No"
        result_span.className = "fail"