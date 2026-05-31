import { useEffect, useState } from "react"

export default function FetchTest() {
  const [notes, setNotes] = useState([])

  useEffect(() => {
    async function load() {
      const res = await fetch("/api/notes", {
        credentials: "include",
      })
      const data = await res.json()
      setNotes(data)
    }

    load()
  }, [])

  return (
    <div>
      {notes.map((note: any) => (
        <div key={note.id}>{note.title}</div>
      ))}
    </div>
  )
}