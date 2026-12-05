/* Site settings - edit this file only.

   ENDPOINTS: where each form is sent. Leave a form empty ("") and it opens WhatsApp instead.
     job      = job application form  (recommended: Google Sheet or email, so WhatsApp is not flooded)
     request  = employer recruitment request form
     contact  = contact form
   Use any of: a Formspree URL, a Web3Forms URL (https://api.web3forms.com/submit),
   or a Google Apps Script web-app URL (see README.md).

   FIELDS: extra values some services need, e.g. Web3Forms:  job: { access_key: "YOUR-KEY" }  */
window.SITE = {
  ENDPOINTS: { job: "", request: "", contact: "" },
  FIELDS:    { job: {}, request: {}, contact: {} },
  WHATSAPP: "923000775000",
  EMAIL: "info@abumuhammadoep.com"
};
