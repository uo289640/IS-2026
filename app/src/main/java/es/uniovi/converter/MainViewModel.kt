package es.uniovi.converter

import android.util.Log
import androidx.lifecycle.LiveData
import androidx.lifecycle.MutableLiveData
import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import kotlinx.coroutines.launch

data class ExchangeInfo(
    val rate: Double,
    val date: String
)

class MainViewModel : ViewModel() {

    var euroToDollar: Double = 1.16
        private set

    private val _exchangeInfo = MutableLiveData(
        ExchangeInfo(rate = 1.16, date = "por defecto")
    )
    val exchangeInfo: LiveData<ExchangeInfo> = _exchangeInfo

    var yaDescargado: Boolean = false

    init {
        Log.d("MainViewModel", "ViewModel created! Fetching data...")
    }

    fun fetchExchangeRate() {
        if (yaDescargado) return

        viewModelScope.launch {
            try {
                val response = RetrofitClient.api.convert("EUR", "USD", 1.0)
                val exchangeRateResponse = response.body()
                if (!response.isSuccessful || exchangeRateResponse == null) {
                    Log.e("MainViewModel", "Error al obtener el cambio: ${response.code()}")
                    return@launch
                }
                euroToDollar = exchangeRateResponse.rates.USD
                yaDescargado = true
                _exchangeInfo.postValue(
                    ExchangeInfo(
                        rate = exchangeRateResponse.rates.USD,
                        date = exchangeRateResponse.date
                    )
                )
                Log.d("MainViewModel", "Cambio actualizado: $euroToDollar (${exchangeRateResponse.date})")
            } catch (e: Exception) {
                Log.e("MainViewModel", "Excepción al obtener el cambio", e)
            }
        }
    }
}