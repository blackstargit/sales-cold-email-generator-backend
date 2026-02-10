import { useEffect, useState } from "react";





const GOOGLE_CLIENT_ID = import.meta.env.VITE_GOOGLE_CLIENT_ID
const API_KEY = import.meta.env.VITE_API_KEY
const SPREADSHEET_ID = import.meta.env.VITE_SPREADSHEET_ID
const RANGE = import.meta.env.VITE_RANGE

const MyComponent = () => {
  const [data, setData] = useState([])
  const [error, setError] = useState(null)

  useEffect(() => {
    const loadGAPI = () => {
      // Create a script element and load the Google API client library
      const script = document.createElement("script")
      script.src = "https://apis.google.com/js/api.js"
      script.onload = () => {
        window.gapi.load("client:auth2", initializeGAPI)
      }
      document.body.appendChild(script)
    }

    const initializeGAPI = () => {
      window.gapi.client
        .init({
          apiKey: API_KEY,
          clientId: GOOGLE_CLIENT_ID,
          discoveryDocs: [
            "https://sheets.googleapis.com/$discovery/rest?version=v4"
          ],
          scope: "https://www.googleapis.com/auth/spreadsheets"
        })
        .then(() => {
          window.gapi.auth2
            .getAuthInstance()
            .signIn()
            .then(() => {
              fetchSheetData()
            })
            .catch((err) => {
              setError("Error signing in: " + err.message)
            })
        })
        .catch((err) => {
          setError("Error initializing Google API client: " + err.message)
          console.log("err", err)
        })
    }

    const fetchSheetData = async () => {
      try {
        const response =
          await window.gapi.client.sheets.spreadsheets.values.get({
            spreadsheetId: SPREADSHEET_ID,
            range: RANGE
          })
        setData(response.result.values)
      } catch (err) {
        setError("Error accessing Google Sheets: " + err.message)
      }
    }

    loadGAPI()

  }, [])

  return (
    <div>
      <h1>Google Sheets Data</h1>
      {error && <p>{error}</p>}
      <table>
        <thead>
          <tr>
            <th>Column 1</th>
            <th>Column 2</th>
            <th>Column 3</th>
            <th>Column 4</th>
          </tr>
        </thead>
        <tbody>
          {data.map((row, index) => (
            <tr key={index}>
              {row.map((cell, cellIndex) => (
                <td key={cellIndex}>{cell}</td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}

export default MyComponent

// import { google } from 'googleapis';

// async function getSheetData(accessToken) {
//   const sheets = google.sheets({ version: 'v4', auth: accessToken });

//   const spreadsheetId = "1Yu85oE1xoacPtG9n_bupkWCp2fgFB5RSjVhHxmZMEls"
//   const range = 'Sheet1!A1:D10';

//   try {
//     const response = await sheets.spreadsheets.values.get({
//       spreadsheetId,
//       range,
//     });

//     console.log('Sheet Data:', response.data.values);
//   } catch (error) {
//     console.error('Error accessing Google Sheets:', error.message);
//   }
// }

// export default getSheetData