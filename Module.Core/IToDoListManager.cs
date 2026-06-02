using System;

namespace Lab.Interfaces
{
    public interface IToDoListManager
    {
        void AddTask(string description);
        void RemoveTask(int id);
        void MarkTaskAsCompleted(int id);
        string[] GetTasks();
    }

    // Testlar xato bermasdan kompilatsiya bo'lishi uchun bo'sh (dummy) klass
    public class ToDoListManager : IToDoListManager
    {
        public void AddTask(string description) { }
        public void RemoveTask(int id) { }
        public void MarkTaskAsCompleted(int id) { }
        public string[] GetTasks() => Array.Empty<string>();
    }
}