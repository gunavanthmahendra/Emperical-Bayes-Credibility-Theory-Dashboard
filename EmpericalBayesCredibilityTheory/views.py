from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from django.http import HttpResponse, JsonResponse
import json
import numpy as np
from . import EBCT


# Create your views here.
def home(request):
    return render(request, "EBCT.html", {})


@csrf_exempt
def populate_grids(request):
    if request.method == "POST":
        print("hello world")
        model = request.POST.get("model")
        number_of_risks = request.POST.get("number_of_risks")
        number_of_years = request.POST.get("number_of_years")
        i = 0
        j = 0
        row_list = []
        print(number_of_risks, number_of_years)
        while i < int(number_of_risks):
            string = ""
            j = 0
            string = string + f""" <div class="row" id="risk_{i}"> """

            while j < int(number_of_years):
                string = (
                    string
                    + f"""<input type="number" class="form-control ebct_input" id="risk_{i}{j}" i="{i}" j="{j}" style="max-width:{(100 / (float(number_of_years))) - 1}%; margin:1.5px"/>"""
                )
                j += 1
            string = string + "</div>"
            row_list.append(string)
            i += 1

        if model == "model2":
            risk_volume_list = []
            i = 0
            while i < int(number_of_risks):
                string = ""
                j = 0
                string = (
                    string
                    + f""" <div class="row" id="volume_{i} style="margin:15px"> """
                )

                while j < int(number_of_years):
                    string = (
                        string
                        + f"""<input type="number" class="form-control ebct_input_vol" id="volume_{i}{j}" i="{i}" j="{j}" style="max-width:{(100 / (float(number_of_years))) - 1}%; margin:1.5px"/>"""
                    )
                    j += 1
                string = string + "</div>"
                risk_volume_list.append(string)
                i += 1
            final_dict = {"risk_list": row_list, "risk_volume_list": risk_volume_list}
            print(risk_volume_list)
            return JsonResponse(final_dict)

        else:
            final_dict = {"risk_list": row_list}
            return JsonResponse(final_dict)


@csrf_exempt
def credibility_premium(request):
    model = request.POST.get("model")
    N = float(request.POST.get("number_of_risks"))
    n = float(request.POST.get("number_of_years"))
    risk_number = int(request.POST.get("risk_number"))
    ebct = EBCT.EmpericalBayesCredibilityTheory(N, n)
    if model == "model2":
        model = 2
        yij = json.loads(request.POST.get("xij"))
        pij = json.loads(request.POST.get("pij"))
        risk_volume = float(request.POST.get("risk_volume"))
        x_given = request.POST.get("x_given")
        y_ij = []
        p_ij = []
        n1 = 0
        while n1 < N:
            i = str(n1)
            n2 = 0
            y_ij.append([])
            p_ij.append([])
            while n2 < n:
                j = str(n2)
                index = i + j
                n2 += 1
                y_ij[n1].append(float(yij[index]))
                p_ij[n1].append(float(pij[index]))

            n1 += 1

        credibility_premium = ebct.EBCT2(
            np.array(y_ij),
            np.array(p_ij),
            future_risk_volume=risk_volume,
            year=risk_number,
            x_given=x_given,
        )

        string = f"""<div>
            <p>P_i is {credibility_premium["p_i"]}</p><br>
            <p>P_bar is {credibility_premium["p_bar"]}</p><br>
            <p>P_star is {credibility_premium["p_star"]}</p><br>
            <p>Risk Means are {credibility_premium["risk_means"]}</p><br>
            <p>Overall Mean is {credibility_premium["overall_mean"]}</p><br>
            <p>e_s2_theta is {credibility_premium["e_s2_theta"]}</p><br>
            <p>var_m_theta is {credibility_premium["var_m_theta"]}</p><br>
            <p>Z is {credibility_premium["Z"]}</p><br>
            <p>credibility_premium is {credibility_premium["credibility_premium"]}</p><br>
            <p>credibility_premium is {credibility_premium["final_premium"]}</p><br>
            </div>
        """

    else:
        model = 1
        yij = json.loads(request.POST.get("xij"))
        y_ij = []
        n1 = 0
        while n1 < N:
            i = str(n1)
            n2 = 0
            y_ij.append([])
            while n2 < n:
                j = str(n2)
                index = i + j
                n2 += 1
                y_ij[n1].append(float(yij[index]))
            n1 += 1
        credibility_premium = ebct.EBCT1(x_ij=y_ij, risk=risk_number)
        string = f"""<div>
            <p>Risk Means are {credibility_premium["risk_means"]}</p><br>
            <p>Overall Mean is {credibility_premium["overall_mean"]}</p><br>
            <p>e_s2_theta is {credibility_premium["e_s2_theta"]}</p><br>
            <p>var_m_theta is {credibility_premium["var_m_theta"]}</p><br>
            <p>Z is {credibility_premium["Z"]}</p><br>
            <p>credibility_premium is {credibility_premium["credibility_premium"]}</p><br>
            </div>
        """
    return HttpResponse(string)
