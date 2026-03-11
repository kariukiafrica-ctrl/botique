import useSWR from 'swr'
import axios from 'axios'

const fetcher = url => axios.get(url).then(res => res.data)

export default function Home() {
  const { data, error } = useSWR('/api/catalog/products/', fetcher)

  if (error) return <div>Failed to load</div>
  if (!data) return <div>Loading...</div>

  return (
    <main>
      <h1>Marketplace</h1>
      <ul>
        {data.map(p => (
          <li key={p.id}>{p.title}</li>
        ))}
      </ul>
    </main>
  )
}
