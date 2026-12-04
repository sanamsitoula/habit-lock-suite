package com.habitlock.spendshield
import android.os.Bundle
import android.os.CountDownTimer
import android.widget.Button
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.spendshield.data.SpendDatabaseHelper
class MainActivity : AppCompatActivity() {
    private var timer: CountDownTimer? = null
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)
        val db = SpendDatabaseHelper(this)
        val tvTimer = findViewById<TextView>(R.id.tvPauseTimer)
        timer = object : CountDownTimer(60000, 1000) {
            override fun onTick(ms: Long) { tvTimer.text = "${ms / 1000}s" }
            override fun onFinish() { tvTimer.text = "0s"; findViewById<Button>(R.id.btnSkipPurchase)?.isEnabled = true }
        }.start()

        findViewById<Button>(R.id.btnSkipPurchase)?.setOnClickListener {
            db.recordSaved("Impulse Shopping Item", 3500.0)
            Toast.makeText(this, "Saved NPR 3,500! Added to your savings goal 🎉", Toast.LENGTH_LONG).show()
            finish()
        }
    }
    override fun onDestroy() { super.onDestroy(); timer?.cancel() }
}
