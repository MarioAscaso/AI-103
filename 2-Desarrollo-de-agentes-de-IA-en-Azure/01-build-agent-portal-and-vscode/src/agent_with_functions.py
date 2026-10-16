import os
import time
from dotenv import load_dotenv
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

def save_image(image_data, filename):
    output_dir = "agent_outputs"
    os.makedirs(output_dir, exist_ok=True)
    file_path = os.path.join(output_dir, filename)
    with open(file_path, "wb") as f:
        f.write(image_data)
    return file_path

def download_container_file(openai_client, annotation, downloaded_files):
    output_dir = "agent_outputs"
    os.makedirs(output_dir, exist_ok=True)

    file_id = getattr(annotation, "file_path", getattr(annotation, "file_citation", annotation)).file_id
    if file_id in downloaded_files:
        return downloaded_files[file_id]

    print(f"\n[Downloading file {file_id}...]")
    try:
        file_info = openai_client.files.retrieve(file_id)
        file_name = getattr(file_info, "filename", f"{file_id}.png")

        file_content = openai_client.files.content(file_id)
        file_path = os.path.join(output_dir, file_name)

        with open(file_path, "wb") as f:
            f.write(file_content.read())

        downloaded_files[file_id] = file_path
        return file_path
    except Exception as e:
        print(f"  -> Aviso: No se pudo descargar el archivo referenciado. Error interno de Azure: {e}")
        return f"[Archivo no disponible - {file_id}]"

def format_output_text(content_item, openai_client, downloaded_files):
    text = getattr(content_item, "text", "")
    annotations = getattr(content_item, "annotations", [])
    if not text or not annotations:
        return text, set()

    replacements = []
    referenced_files = set()

    for annotation in annotations:
        output_path = download_container_file(openai_client, annotation, downloaded_files)
        replacement_text = f"{annotation.filename} (saved to {output_path})"
        referenced_files.add(output_path)

        start_index = getattr(annotation, "start_index", None)
        end_index = getattr(annotation, "end_index", None)
        if start_index is not None and end_index is not None:
            replacements.append((start_index, end_index, replacement_text))
            continue

        annotated_text = getattr(annotation, "text", "")
        if annotated_text:
            text = text.replace(annotated_text, replacement_text)

    for start_index, end_index, replacement_text in sorted(replacements, reverse=True):
        text = f"{text[:start_index]}{replacement_text}{text[end_index:]}"

    return text, referenced_files


def main():
    load_dotenv()
    project_endpoint = os.environ.get("PROJECT_ENDPOINT")
    agent_name = os.environ.get("AGENT_NAME", "AgentCougar")

    if not project_endpoint or project_endpoint == '<your_project_endpoint>':
        print("Error: PROJECT_ENDPOINT environment variable not set")
        return

    print("Connecting to Microsoft Foundry project...")
    credential = DefaultAzureCredential()
    project_client = AIProjectClient(
        credential=credential,
        endpoint=project_endpoint
    )

    openai_client = project_client.get_openai_client()

    print(f"Loading agent: {agent_name}")
    agent = project_client.agents.get(agent_name=agent_name)
    print(f"Connected to agent: {agent.name} (id: {agent.id})")

    conversation = openai_client.conversations.create(items=[])
    print(f"Conversation created (id: {conversation.id})")

    print("\n" + "="*60)
    print("IT Support Agent Ready!")
    print("Ask questions, request data analysis, or get help.")
    print("Type 'exit' to quit.")
    print("="*60 + "\n")

    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in ['exit', 'quit', 'bye']:
            print("Goodbye!")
            break
        if not user_input:
            continue

        openai_client.conversations.items.create(
            conversation_id=conversation.id,
            items=[{"type": "message", "role": "user", "content": user_input}]
        )

        print("\n[Agent is thinking...]")
        response = openai_client.responses.create(
            conversation=conversation.id,
            extra_body={"agent_reference": {"name": agent.name, "type": "agent_reference"}},
            input=""
        )

        handled_output = False
        downloaded_files = {}
        referenced_files = set()
        image_count = 0

        if hasattr(response, "output") and response.output:
            for item in response.output:
                item_type = getattr(item, "type", "")
                if item_type == "message" and getattr(item, "content", None):
                    for content_item in item.content:
                        if getattr(content_item, "type", "") != "output_text":
                            continue
                        formatted_text, message_files = format_output_text(
                            content_item, openai_client, downloaded_files
                        )
                        referenced_files.update(message_files)
                        if formatted_text:
                            print(f"\nAgent: {formatted_text}\n")
                            handled_output = True
                elif hasattr(item, "text") and item.text:
                    print(f"\nAgent: {item.text}\n")
                    handled_output = True
                elif item_type == "image":
                    image_count += 1
                    filename = f"chart_{image_count}.png"
                    if hasattr(item, "image") and hasattr(item.image, "data"):
                        file_path = save_image(item.image.data, filename)
                        print(f"\n[Agent generated a chart - saved to: {file_path}]")
                    else:
                        print("\n[Agent generated an image]")
                    handled_output = True

            for file_path in downloaded_files.values():
                if file_path not in referenced_files:
                    print(f"\n[Agent generated a file - saved to: {file_path}]")
                    handled_output = True

        if not handled_output and hasattr(response, "output_text") and response.output_text:
            print(f"\nAgent: {response.output_text}\n")

if __name__ == '__main__':
    main()
