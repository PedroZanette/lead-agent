import json

def classificar_lead(nome, canal, mensagem, urgencia):
    msg = mensagem.lower()

    categoria = "geral"
    prioridade = "média"
    proxima_acao = "revisar manualmente"
    resposta_sugerida = f"Olá, {nome}! Obrigado pelo contato. Vamos analisar sua mensagem e retornar em breve."

    if "preço" in msg or "valor" in msg or "quanto custa" in msg:
        categoria = "comercial"
        proxima_acao = "encaminhar para time comercial"
        resposta_sugerida = f"Olá, {nome}! Obrigado pelo seu interesse. Posso te ajudar com informações sobre valores e próximos passos."

    if "suporte" in msg or "erro" in msg or "problema" in msg:
        categoria = "suporte"
        proxima_acao = "encaminhar para atendimento técnico"
        resposta_sugerida = f"Olá, {nome}! Entendi que você precisa de suporte. Vamos te ajudar com isso."

    if "parceria" in msg or "colaboração" in msg:
        categoria = "parceria"
        proxima_acao = "encaminhar para responsável por parcerias"
        resposta_sugerida = f"Olá, {nome}! Obrigado pelo contato. Sua proposta de parceria será analisada."

    if urgencia.lower() == "alta" or "urgente" in msg or "hoje" in msg:
        prioridade = "alta"

    resumo = f"Lead vindo de {canal}, classificado como {categoria}, com prioridade {prioridade}."

    return {
        "nome": nome,
        "canal": canal,
        "categoria": categoria,
        "prioridade": prioridade,
        "resumo": resumo,
        "proxima_acao": proxima_acao,
        "resposta_sugerida": resposta_sugerida
    }


if __name__ == "__main__":
    exemplo = classificar_lead(
        nome="Maria",
        canal="Instagram",
        mensagem="Oi, queria entender valores e tenho interesse em começar logo. É urgente.",
        urgencia="alta"
    )

    print(json.dumps(exemplo, indent=2, ensure_ascii=False))