import { useState } from "react";
import axios from "axios";

export default function App() {
  const [incomes, setIncomes] = useState([{ source: "", amount: "", expenses: "" }]);
  const [result, setResult] = useState(null);

  const addIncome = () => {
    setIncomes([...incomes, { source: "", amount: "", expenses: "" }]);
  };

  const updateIncome = (index, field, value) => {
    const updated = [...incomes];
    updated[index][field] = value;
    setIncomes(updated);
  };

  const calculate = async () => {
    const res = await axios.post("http://localhost:8000/calculate-and-save", {
      incomes: incomes.map(i => ({
        source: i.source,
        amount: Number(i.amount),
        expenses: Number(i.expenses)
      })),
      checks_per_year: 52
    });
    setResult(res.data);
  };

  return (
    <div>
      <h2>1099 Tax App</h2>
      {incomes.map((inc, i) => (
        <div key={i}>
          <input placeholder="Source" onChange={(e) => updateIncome(i, "source", e.target.value)} />
          <input placeholder="Amount" onChange={(e) => updateIncome(i, "amount", e.target.value)} />
          <input placeholder="Expenses" onChange={(e) => updateIncome(i, "expenses", e.target.value)} />
        </div>
      ))}
      <button onClick={addIncome}>Add Income</button>
      <button onClick={calculate}>Calculate</button>

      {result && <p>Total Tax: {result.total_tax}</p>}
    </div>
  );
}
