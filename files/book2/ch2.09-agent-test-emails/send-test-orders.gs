/**
 * Sends Funmi's three sample catering orders plus two decoys, for testing the
 * Workspace Studio agent in Chapter 2.9.
 *
 * Run this from a DIFFERENT Google account from the one that owns the agent,
 * so the emails arrive as new mail and the agent's starter fires.
 *  1. Set TO to the address of the account that runs the agent.
 *  2. Paste this file into a new project at https://script.google.com.
 *  3. Run sendAllTestEmails (or sendOneOrder to send just the first order).
 * The order forms are created as PDFs on the fly; you don't need to upload anything.
 */
const TO = 'funmi@your-workspace-domain.com';   // <-- change this

const ORDERS = [
  ['Grace Whitfield', 'Baby shower', 'Saturday, January 23, 2027', '1:00 p.m. – 4:00 p.m.', 'Whitfield home, 88 Oak Terrace, Bexley, OH', 35, 'Small Chops Reception', 'Dessert table', 'Two guests are vegan. No peanuts please.', 'Whitfield'],
  ['Marcus Delgado (Linden Park Neighbors)', 'Winter community lunch', 'Saturday, February 6, 2027', '12:00 p.m. – 2:30 p.m.', 'Linden Park Community Center, Columbus, OH', 80, 'Classic Buffet', 'Beverage station', 'Please include a vegetarian main. Setup from 11 a.m.', 'Linden Park'],
  ['Dr. Helen Cho (Short North Dental)', 'Staff appreciation dinner', 'Friday, January 15, 2027', '6:30 p.m. – 9:00 p.m.', 'Short North Dental, 1100 N High St, Columbus, OH', 24, 'West African Feast', "Celebration cake ('Thank you team!')", 'One guest is gluten-free.', 'Short North Dental']
];

function orderPdf_(o) {
  const rows = [['Customer name', o[0]], ['Event', o[1]], ['Event date', o[2]], ['Time', o[3]], ['Address', o[4]],
                ['Number of guests', o[5]], ['Menu', o[6]], ['Add-ons', o[7]], ['Dietary needs / notes', o[8]]]
    .map(r => '<tr><td style="font-weight:bold;padding:6px 18px 6px 0">' + r[0] + '</td><td>' + r[1] + '</td></tr>').join('');
  const html = '<h2>Funmi\'s Kitchen – Catering order form</h2><table style="font-family:Arial;font-size:12pt">' + rows +
               '</table><p style="font-size:9pt"><i>Sample order form. All details are fictional.</i></p>';
  return Utilities.newBlob(html, 'text/html', 'form.html').getAs('application/pdf')
                  .setName('Catering order form - ' + o[9] + '.pdf');
}

function sendOrder_(o) {
  const subject = 'Catering order – ' + o[1] + ', ' + o[2].split(', ').slice(1).join(', ');
  const body = 'Hi Funmi,\n\nPlease find our catering order form attached for ' + o[5] +
               ' guests.\nLet me know if you need anything else.\n\nThanks,\n' + o[0].split(' (')[0];
  GmailApp.sendEmail(TO, subject, body, { name: o[0], attachments: [orderPdf_(o)] });
}

function sendOneOrder() { sendOrder_(ORDERS[0]); }

function sendAllTestEmails() {
  ORDERS.forEach(sendOrder_);
  // Decoy 1: an attachment but not a catering order. The agent must NOT run.
  const inv = Utilities.newBlob('<h2>Spring Valley Flour Co. – Invoice INV-2207</h2><p>Total due: $304.00 by December 18, 2026</p>',
                                'text/html', 'inv.html').getAs('application/pdf').setName('Invoice INV-2207 - Spring Valley Flour.pdf');
  GmailApp.sendEmail(TO, 'Invoice INV-2207 for your order', 'Hello Funmi,\n\nYour invoice is attached.\n\nSpring Valley Flour Co.',
                     { name: 'Spring Valley Flour Co.', attachments: [inv] });
  // Decoy 2: the right words in the subject but no attachment.
  GmailApp.sendEmail(TO, 'Catering order question', 'Hi Funmi, do you cater for 15 people? I haven\'t filled in the form yet. Thanks, Jo',
                     { name: 'Jo Martin' });
}
