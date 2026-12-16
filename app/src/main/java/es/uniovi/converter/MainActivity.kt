package es.uniovi.converter

import android.os.Bundle
import android.view.View
import android.widget.EditText
import android.widget.TextView
import android.widget.Toast
import androidx.activity.viewModels
import androidx.appcompat.app.AppCompatActivity

class MainActivity : AppCompatActivity() {

    private lateinit var editTextEuros: EditText
    private lateinit var editTextDollars: EditText
    private lateinit var textViewExchangeInfo: TextView
    private val viewModel: MainViewModel by viewModels()

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)

        editTextEuros = findViewById(R.id.editTextEuros)
        editTextDollars = findViewById(R.id.editTextDollars)
        textViewExchangeInfo = findViewById(R.id.textViewExchangeInfo)

        viewModel.exchangeInfo.observe(this) { info ->
            textViewExchangeInfo.text = "1 EUR = ${info.rate} USD (${info.date})"
        }

        viewModel.fetchExchangeRate()
    }

    fun onClickToDollars(view: View) {
        Toast.makeText(this, "¡Me han pulsado!", Toast.LENGTH_SHORT).show()
        convert(editTextEuros, editTextDollars, viewModel.euroToDollar)
    }

    fun onClickToEuros(view: View) {
        Toast.makeText(this, "¡Me han pulsado!", Toast.LENGTH_SHORT).show()
        convert(editTextDollars, editTextEuros, 1.0 / viewModel.euroToDollar)
    }

    private fun convert(source: EditText, destination: EditText, factor: Double) {
        val text = source.text.toString()
        val value = text.toDoubleOrNull()
        if (value == null) {
            destination.setText("")
            return
        }
        destination.setText((value * factor).toString())
    }
}