using System;
using System.Linq;
using Microsoft.EntityFrameworkCore;

namespace SimpleEFCoreApp
{
    // 1. Represents ONE ROW in the table
    public class Student 
    {
        public int Id { get; set; }
        public string Name { get; set; }
    }

    // 2. Represents the WHOLE DATABASE
    public class MyDatabase : DbContext 
    {
        // This is the "Students" table
        public DbSet<Student> Students { get; set; }

        // Configure the database connection (using local SQL Server)
        protected override void OnConfiguring(DbContextOptionsBuilder optionsBuilder)
        {
            optionsBuilder.UseSqlServer("Server=.;Database=SimpleStudentDb;Trusted_Connection=True;TrustServerCertificate=True;");
        }
    }

    class Program
    {
        static void Main(string[] args)
        {
            // Open database session
            MyDatabase db = new MyDatabase();

            // Creates the database and table if it doesn't already exist
            db.Database.EnsureCreated();

            // 1. ADD: Inserts a new student into the table
            db.Students.Add(new Student { Name = "Ram" });
            db.SaveChanges(); // Saves to real database
            Console.WriteLine("Added Ram successfully.");

            // 2. GET: Reads all students from the table
            var allStudents = db.Students.ToList();
            Console.WriteLine("\n--- Student List ---");
            foreach (var student in allStudents)
            {
                Console.WriteLine($"ID: {student.Id}, Name: {student.Name}");
            }

            // 3. DELETE: Removes student with Id = 1
            var s = db.Students.Find(1);
            if (s != null)
            {
                db.Students.Remove(s);
                db.SaveChanges();
                Console.WriteLine("\nDeleted student with ID 1 successfully.");
            }
        }
    }
}