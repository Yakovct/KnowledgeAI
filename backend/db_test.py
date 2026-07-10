from app.repositories.conversation_repository import ConversationRepository

repo = ConversationRepository()

conversation = repo.create()

print(conversation)

print(repo.get(conversation["id"]))

print(repo.get_all())