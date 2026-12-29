using Microsoft.AspNetCore.Http;
using Microsoft.AspNetCore.Mvc;

namespace SessionDemo.Controllers
{
    public class HomeController : Controller
    {
        // 1. SET: Store data in the session
        public IActionResult Index()
        {
            HttpContext.Session.SetString("uname", "Roshan");
            HttpContext.Session.SetString("pwd", "1234567");

            return RedirectToAction("Get");
        }

        // 2. GET: Read data from the session
        public IActionResult Get()
        {
            string uname = HttpContext.Session.GetString("uname");
            string pwd = HttpContext.Session.GetString("pwd");

            ViewBag.username = uname;
            ViewBag.password = pwd;

            return View();
        }
    }
}