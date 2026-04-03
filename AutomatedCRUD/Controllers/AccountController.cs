using Microsoft.AspNetCore.Mvc;
using EstudiantesApp.Models;

namespace EstudiantesApp.Controllers
{
    public class AccountController : Controller
    {
        // Usuario hardcodeado simple, sin Identity
        private const string USER = "admin";
        private const string PASS = "admin123";

        public IActionResult Login() => View();

        [HttpPost]
        public IActionResult Login(LoginViewModel model)
        {
            if (model.Usuario == USER && model.Password == PASS)
            {
                HttpContext.Session.SetString("usuario", model.Usuario);
                return RedirectToAction("Index", "Estudiantes");
            }

            ModelState.AddModelError("", "Usuario o contraseña incorrectos");
            return View(model);
        }

        public IActionResult Logout()
        {
            HttpContext.Session.Clear();
            return RedirectToAction("Login");
        }
    }
}