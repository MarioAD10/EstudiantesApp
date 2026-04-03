using Microsoft.AspNetCore.Mvc;
using EstudiantesApp.Data;
using EstudiantesApp.Models;

namespace EstudiantesApp.Controllers
{
    public class EstudiantesController : Controller
    {
        private readonly AppDbContext _db;

        public EstudiantesController(AppDbContext db)
        {
            _db = db;
        }

        private bool EstaAutenticado() =>
            HttpContext.Session.GetString("usuario") != null;

        public IActionResult Index()
        {
            if (!EstaAutenticado()) return RedirectToAction("Login", "Account");
            return View(_db.Estudiantes.ToList());
        }

        public IActionResult Create()
        {
            if (!EstaAutenticado()) return RedirectToAction("Login", "Account");
            return View();
        }

        [HttpPost]
        public IActionResult Create(Estudiante e)
        {
            if (!ModelState.IsValid) return View(e);
            _db.Estudiantes.Add(e);
            _db.SaveChanges();
            return RedirectToAction("Index");
        }

        public IActionResult Edit(int id)
        {
            if (!EstaAutenticado()) return RedirectToAction("Login", "Account");
            var e = _db.Estudiantes.Find(id);
            if (e == null) return NotFound();
            return View(e);
        }

        [HttpPost]
        public IActionResult Edit(Estudiante e)
        {
            if (!ModelState.IsValid) return View(e);
            _db.Estudiantes.Update(e);
            _db.SaveChanges();
            return RedirectToAction("Index");
        }

        public IActionResult Delete(int id)
        {
            if (!EstaAutenticado()) return RedirectToAction("Login", "Account");
            var e = _db.Estudiantes.Find(id);
            if (e == null) return NotFound();
            return View(e);
        }

        [HttpPost, ActionName("Delete")]
        public IActionResult DeleteConfirmed(int id)
        {
            var e = _db.Estudiantes.Find(id);
            if (e != null)
            {
                _db.Estudiantes.Remove(e);
                _db.SaveChanges();
            }
            return RedirectToAction("Index");
        }
    }
}
