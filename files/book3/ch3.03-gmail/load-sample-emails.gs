/**
 * Inserts the sample .eml files into the Gmail inbox of the account that runs it
 * (for example, a demo account for Ava Novak).
 *  1. In Google Drive, create a folder called  Book3-sample-emails  and upload the .eml files.
 *  2. Paste this file into a new project at https://script.google.com.
 *  3. Click Services (+), add "Gmail API", then run loadSampleEmails once.
 * Messages keep their original date. __ME__ is replaced with the signed-in address.
 */
const FOLDER_NAME = 'Book3-sample-emails';
function loadSampleEmails() {
  const me = Session.getActiveUser().getEmail();
  const files = DriveApp.getFoldersByName(FOLDER_NAME).next().getFiles();
  while (files.hasNext()) {
    const f = files.next();
    if (!f.getName().toLowerCase().endsWith('.eml')) continue;
    const text = f.getBlob().getDataAsString('UTF-8').split('__ME__').join(me);
    Gmail.Users.Messages.insert(
      { raw: Utilities.base64EncodeWebSafe(Utilities.newBlob(text).getBytes()), labelIds: ['INBOX', 'UNREAD'] },
      'me', null, { internalDateSource: 'dateHeader' });
    Logger.log('Inserted ' + f.getName());
  }
}
