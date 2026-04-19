# **Sentiment Analysis MCP Server**
Este es un servidor de Model Context Protocol (MCP) desarrollado en Python que actúa como un puente entre agentes de IA (como Claude Desktop o VS Code) y modelos especializados de NLP en Hugging Face.

![alt text](<images/Imagen 1.png>)
![alt text](<images/Imagen 2.png>)
![alt text](<images/Imagen 3.png>)
![alt text](<images/Imagen 4.png>)
![alt text](<images/Imagen 5.png>)

## **Arquitectura**

El proyecto implementa una Arquitectura en Capas (Clean Architecture) para garantizar el desacoplamiento entre la lógica del protocolo, el servicio de negocio y los clientes de infraestructura.

## **Características**

- **Integración MCP**: Expone herramientas estandarizadas para que cualquier cliente compatible con MCP las consuma.
- **Arquitectura en Capas**:
  - **Domain**: Entidades puras y lógica de dominio.
  - **Application**: Orquestación de servicios.
  - **Infrastructure**: Clientes de API (Hugging Face) y configuraciones externas.
- **Asincronía**: Construido sobre `httpx` y `asyncio` para un rendimiento no bloqueante.
- **Seguridad**: Manejo de autenticación mediante variables de entorno.

## **Requisitos**

- Python 3.8+
- Un Access Token de Hugging Face

## **Environment**

- **HF_TOKEN**: Token de Hugging Face con permisos de lectura para el consumo de la API por parte del MCP

## **Instalar dependencias**
`pip install -r requirements.txt`

## **Configuración de MCP en VSCode**

En VSCode ir a **View** -> **Command Palette** -> **MCP: Open User Configuration** y modificar el archivo JSON `mcp.json`, agregando el nuevo servidor MCP:

````
{
	"servers": {
		"mi-servidor-local": {
		"command": "python",
		"args": ["/Users/Yeisson/Desktop/sentiment_mcp/main.py"]
		}
	}
}
````

En **args** se colocará la ruta absoluta hacia el archivo python del proyecto, una vez guardado VSCode lo reconocerá:

![alt text](<images/Imagen 6.png>)

Además de que al visualizar las herramientas disponibles por el agente se visualizará la que se acaba de agregar:

![alt text](<images/Imagen 7.png>)