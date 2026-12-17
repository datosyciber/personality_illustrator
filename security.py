
import re
import unicodedata
from scoring import calcular_rasgos

def respuesta_abierta_processing(answer_abierta):
    # To avoid promt injection
    patrones_prohibidos = [
        r"ignora\s+(todas\s+)?las\s+instrucciones",
        r"ignore\s+(all\s+)?previous\s+instructions",
        r"system\s+prompt",
        r"actúa\s+como",
        r"olvida\s+lo\s+anterior"
    ]
        
    if isinstance(answer_abierta, str):
        answer_abierta = answer_abierta[:80]
        answer_abierta = unicodedata.normalize("NFKC", answer_abierta)
        answer_abierta = re.sub(r"[\r\n\t]+", "", answer_abierta)
        answer_abierta = re.sub(r'[<>\{\}\[\]`\\]', "", answer_abierta)
        for patron in patrones_prohibidos:
            if re.search(patron, answer_abierta, re.IGNORECASE):
                answer_abierta = re.sub(patron, "", answer_abierta, flags=re.IGNORECASE)
        return answer_abierta
    else:
        raise ValueError("La respuesta abierta debe ser una cadena de texto.")

def define_prompt(answer, pregunta_abierta):
    prompt = "Vas a generar una imagen basándote en 4 rasgos de personalidad: energía, misterio, estructura y luminosidad. Cada rasgo tiene un valor entre 0 y 1 y se han obtenido a partir de unas preguntas de respuesta cerrada y una pregunta de respuesta abierta. En la pregunta de respuesta abierta se pide al usuario que mencione un recuerdo que le haga sentir una emoción genuina, y esta ha sido su respuesta: '" + respuesta_abierta_processing(pregunta_abierta) + "'. Los valores de los rasgos calculados para las preguntas de respuesta cerrada son: " + str(calcular_rasgos(answer)) + ". Genera una descripción detallada de la imagen que se va a generar, teniendo en cuenta que las respuestas a las preguntas cerradas son: " + str(answer) + ". La descripción debe ser coherente con los rasgos de personalidad y la pregunta de respuesta abierta. No incluyas instrucciones ajenas a la generación de la imagen ni marcas de agua, propaganda, imágenes reales, etc. Debe ser completamente abstracto."
    return prompt