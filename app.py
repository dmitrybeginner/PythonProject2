from http.server import HTTPServer, BaseHTTPRequestHandler
import os


class ContactsHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        """Обрабатывает любой GET-запрос и возвращает contacts.html"""
        try:
            # Читаем HTML-файл через with open()
            with open('contacts.html', 'r', encoding='utf-8') as file:
                html_content = file.read()

            # Отправляем успешный ответ
            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()

            # Отправляем HTML-контент
            self.wfile.write(html_content.encode('utf-8'))

        except FileNotFoundError:
            # Если файл не найден
            self.send_response(404)
            self.send_header('Content-type', 'text/plain; charset=utf-8')
            self.end_headers()
            self.wfile.write("Файл contacts.html не найден".encode('utf-8'))

        except Exception as e:
            # Обработка других ошибок
            self.send_response(500)
            self.send_header('Content-type', 'text/plain; charset=utf-8')
            self.end_headers()
            self.wfile.write(f"Ошибка сервера: {str(e)}".encode('utf-8'))


def run_server(port=8000):
    """Запускает HTTP сервер"""
    server_address = ('', port)
    httpd = HTTPServer(server_address, ContactsHandler)
    print(f'Сервер запущен на http://localhost:{port}')
    print('На любой GET-запрос будет возвращаться contacts.html')
    print('Для остановки сервера нажмите Ctrl+C')

    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nОстанавливаем сервер...")
        httpd.shutdown()


if __name__ == '__main__':
    run_server()