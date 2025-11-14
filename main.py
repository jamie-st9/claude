#!/usr/bin/env python3
"""
간단한 할 일 관리 애플리케이션
"""
import json
import os
from datetime import datetime


class TodoApp:
    def __init__(self, filename='todos.json'):
        self.filename = filename
        self.todos = self.load_todos()

    def load_todos(self):
        """저장된 할 일 목록 불러오기"""
        if os.path.exists(self.filename):
            with open(self.filename, 'r', encoding='utf-8') as f:
                return json.load(f)
        return []

    def save_todos(self):
        """할 일 목록 저장하기"""
        with open(self.filename, 'w', encoding='utf-8') as f:
            json.dump(self.todos, f, ensure_ascii=False, indent=2)

    def add_todo(self, task):
        """새로운 할 일 추가"""
        todo = {
            'id': len(self.todos) + 1,
            'task': task,
            'completed': False,
            'created_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        self.todos.append(todo)
        self.save_todos()
        print(f"✓ 할 일이 추가되었습니다: {task}")

    def list_todos(self):
        """할 일 목록 출력"""
        if not self.todos:
            print("할 일이 없습니다.")
            return

        print("\n=== 할 일 목록 ===")
        for todo in self.todos:
            status = "✓" if todo['completed'] else "○"
            print(f"{status} [{todo['id']}] {todo['task']}")
        print()

    def complete_todo(self, todo_id):
        """할 일 완료 처리"""
        for todo in self.todos:
            if todo['id'] == todo_id:
                todo['completed'] = True
                self.save_todos()
                print(f"✓ 완료: {todo['task']}")
                return
        print(f"ID {todo_id}번 할 일을 찾을 수 없습니다.")

    def delete_todo(self, todo_id):
        """할 일 삭제"""
        for i, todo in enumerate(self.todos):
            if todo['id'] == todo_id:
                deleted_task = self.todos.pop(i)
                self.save_todos()
                print(f"✓ 삭제됨: {deleted_task['task']}")
                return
        print(f"ID {todo_id}번 할 일을 찾을 수 없습니다.")


def main():
    """메인 함수"""
    app = TodoApp()

    print("=== 할 일 관리 앱 ===")
    print("명령어: add, list, complete, delete, quit")

    while True:
        command = input("\n명령어를 입력하세요: ").strip().lower()

        if command == 'quit' or command == 'q':
            print("프로그램을 종료합니다.")
            break

        elif command == 'add' or command == 'a':
            task = input("할 일을 입력하세요: ").strip()
            if task:
                app.add_todo(task)

        elif command == 'list' or command == 'l':
            app.list_todos()

        elif command == 'complete' or command == 'c':
            try:
                todo_id = int(input("완료할 할 일의 ID를 입력하세요: "))
                app.complete_todo(todo_id)
            except ValueError:
                print("올바른 숫자를 입력하세요.")

        elif command == 'delete' or command == 'd':
            try:
                todo_id = int(input("삭제할 할 일의 ID를 입력하세요: "))
                app.delete_todo(todo_id)
            except ValueError:
                print("올바른 숫자를 입력하세요.")

        else:
            print("알 수 없는 명령어입니다. (add, list, complete, delete, quit)")


if __name__ == '__main__':
    main()
