using Microsoft.EntityFrameworkCore;
using EstudiantesApp.Models;

namespace EstudiantesApp.Data
{
    public class AppDbContext : DbContext
    {
        public AppDbContext(DbContextOptions<AppDbContext> options) : base(options) { }

        public DbSet<Estudiante> Estudiantes { get; set; }
    }
}
