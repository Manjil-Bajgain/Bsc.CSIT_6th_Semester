using System;
using System.Collections.Generic;
using System.Linq;
using Microsoft.EntityFrameworkCore;

namespace DatabaseOperations
{
    // 1. Model Class (From Note)
    public class Student
    {
        public int StudentId { get; set; }
        public string Name { get; set; }
        public int RollNo { get; set; }
        public string Class { get; set; }
    }

    // 2. DbContext Class (From Note)
    public class StudentContext : DbContext
    {
        public DbSet<Student> tblStudent { get; set; }

        protected override void OnConfiguring(DbContextOptionsBuilder optionsBuilder)
        {
            optionsBuilder.UseSqlite("Data Source=students.db");
        }
    }

    // 3. CRUD Operations Class (From Note: EFCoreTest)
    public class EFCoreTest
    {
        private StudentContext _context = new StudentContext();

        public EFCoreTest()
        {
            // Auto-creates DB and tblStudent table
            _context.Database.EnsureCreated();
        }

        // READ ALL
        public List<Student> GetAll()
        {
            return _context.tblStudent.ToList();
        }

        // INSERT / CREATE
        public void InsertStudent(Student stud)
        {
            _context.Add(stud);
            _context.SaveChanges();
        }

        // UPDATE / EDIT
        public int EditStudent(Student stud)
        {
            if (stud.StudentId == -1) return 0;

            var existing = _context.tblStudent.Find(stud.StudentId);
            if (existing == null) return 0;

            try
            {
                // Update properties
                existing.Name = stud.Name;
                existing.RollNo = stud.RollNo;
                existing.Class = stud.Class;

                _context.Update(existing);
                return _context.SaveChanges();
            }
            catch (DbUpdateConcurrencyException)
            {
                return 0;
            }
        }

        // DELETE
        public int DeleteStudent(int studentId)
        {
            if (studentId == -1) return 0;

            var stud = _context.tblStudent.FirstOrDefault(m => m.StudentId == studentId);
            if (stud == null) return 0;

            _context.tblStudent.Remove(stud);
            return _context.SaveChanges();
        }

        // DISPLAY HELPER
        public void ShowStudents(List<Student> students)
        {
            foreach (var s in students)
            {
                Console.WriteLine($"Student ID: {s.StudentId}, Name: {s.Name}, RollNo: {s.RollNo}, Class: {s.Class}");
            }
        }
    }

    // 4. Main Program (From Note)
    class Program
    {
        static void Main(string[] args)
        {
            EFCoreTest test = new EFCoreTest();

            // 1. Initial Read
            Console.WriteLine("--- Initial Records ---");
            test.ShowStudents(test.GetAll());

            // 2. Insert Student
            Student stud = new Student
            {
                Name = "Ram",
                RollNo = 31,
                Class = "Sixth Sem"
            };
            test.InsertStudent(stud);
            Console.WriteLine("\n--- After Insert ---");
            test.ShowStudents(test.GetAll());

            // 3. Update Student
            stud.Name = "Updated Name";
            test.EditStudent(stud);
            Console.WriteLine("\n--- After Update ---");
            test.ShowStudents(test.GetAll());

            // 4. Delete Student
            test.DeleteStudent(stud.StudentId);
            Console.WriteLine("\n--- After Delete ---");
            test.ShowStudents(test.GetAll());
        }
    }
}