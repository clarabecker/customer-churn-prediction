from fastapi import FastAPI
from data.data_request import Request, Genero, MultipleLines, InternetServices, ContractType, PaymentMethods
from validations import tratar_genero, tratar_multiplelines, multiplelines_ex, tratar_internetservices, internetservices_ex, contrato_mensal, contrato_umano, contrato_doisanos, pagamento_credito, pagamento_eletronico, pagamento_email 
from data.data_response import Response
import numpy as np
import pandas as pd
import joblib

modelo = joblib.load('../model/modelo.joblib')

app = FastAPI()

@app.post("/prediction")
def churn_prediction(req : Request):

    # tratamento da entrada de todos os atributos da requisição
    gen = tratar_genero(req.gender)
    multiple = tratar_multiplelines(req.MultipleLine)
    ex_multiple = multiplelines_ex(req.MultipleLine)
    internet_services = tratar_internetservices(req.InternetService)
    ex_internet = internetservices_ex(req.InternetService)
    online_security = tratar_internetservices(req.OnlineSecurity)
    ex_onlines =  internetservices_ex(req.OnlineSecurity)
    online_backup = tratar_internetservices(req.OnlineBackup)
    ex_onlineb = internetservices_ex(req.OnlineBackup)
    device_protection = tratar_internetservices(req.DeviceProtection)
    ex_devicep = internetservices_ex(req.DeviceProtection)
    tech_support = tratar_internetservices(req.TechSupport)
    ex_techsupport = internetservices_ex(req.TechSupport)
    streamming_tv = tratar_internetservices(req.StreamingTV)
    ex_streammingT = internetservices_ex(req.StreamingTV)
    streammingM = tratar_internetservices(req.StreamingMovies)
    ex_streammingM = internetservices_ex(req.StreamingMovies)
    cont_mensal = contrato_mensal(req.Contract_Type)
    cont_umano = contrato_umano(req.Contract_Type)
    cont_doisanos = contrato_doisanos(req.Contract_Type)
    pag_credito = pagamento_credito(req.PaymentMethod)
    pag_eletronico = pagamento_eletronico(req.PaymentMethod)
    pag_email = pagamento_email(req.PaymentMethod)

    # lista input dos dados para previsão 
    prediction_data = np.array([[
                            req.SeniorCitizen, 
                            req.tenure, 
                            req.MonthlyCharges, 
                            req.Partner_Yes,
                            req.Dependents_Yes,
                            req.PhoneService_Yes,
                            gen,
                            req.PaperlessBilling_Y,
                            ex_multiple,
                            multiple,
                            internet_services,
                            ex_internet,
                            ex_onlines,
                            online_security,
                            ex_onlineb,
                            online_backup,
                            ex_devicep, 
                            device_protection,
                            ex_techsupport,
                            tech_support,
                            streamming_tv,
                            ex_streammingT,
                            ex_streammingM,
                            streammingM,
                            cont_mensal, 
                            cont_umano, 
                            cont_doisanos, 
                            pag_credito,
                            pag_eletronico,
                            pag_email
                            ]])

    try:
        prediction = modelo.predict(prediction_data)
        print(prediction_data)

        probability = modelo.predict_proba(prediction_data)

        # tratamento do resultado para boolean e atribuição da variável de probabilidade 
        probability_value = probability[0][1]
        prediction_bool = bool(prediction[0])  

        response = Response(result=prediction_bool, probability=probability_value)
        return response 
    except Exception as e: 
        print(f"Erro: {e}")
        return {"erro" : f"{str(e)} e prediction data {prediction_data}"}


