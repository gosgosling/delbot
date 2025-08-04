import logging
from telegram import Update, Message
from telegram.ext import (
    Application,
    MessageHandler,
    filters,
    ContextTypes,
    CallbackContext
)

# Настройка логирования
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Токен вашего бота (замените на свой)
TOKEN = '8474889296:AAH2NRFnNlcK6f5LZwVsQ-hd0y2-KERYxVI'

async def delete_system_messages(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Удаляем системные сообщения в чате."""
    message = update.message
    
    # Проверяем, является ли сообщение системным
    if (message.new_chat_members or message.left_chat_member or 
        message.group_chat_created or message.supergroup_chat_created or 
        message.channel_chat_created or message.migrate_to_chat_id or 
        message.migrate_from_chat_id or message.pinned_message or
        message.delete_chat_photo or message.new_chat_title or
        message.new_chat_photo or message.message_auto_delete_timer_changed):
        
        try:
            await message.delete()
            logger.info(f"Удали системное сообщение в чате {message.chat.id}")
        except Exception as e:
            logger.error(f"Ошибка при удалении сообщения: {e}")

def main() -> None:
    """Запуск бота."""
    # Создаем Application и передаем токен бота
    application = Application.builder().token(TOKEN).build()

    # Добавляем обработчик для системных сообщений
    application.add_handler(MessageHandler(filters.ALL, delete_system_messages))

    # Запускаем бота
    application.run_polling()

if __name__ == '__main__':
    main()