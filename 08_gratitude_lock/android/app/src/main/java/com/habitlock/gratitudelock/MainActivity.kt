package com.habitlock.gratitudelock
import android.os.Bundle
import android.widget.Button
import android.widget.EditText
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.gratitudelock.data.GratitudeDatabaseHelper
class MainActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)
        val db = GratitudeDatabaseHelper(this)
        findViewById<Button>(R.id.btnSaveGratitude)?.setOnClickListener {
            val i1 = findViewById<EditText>(R.id.etItem1)?.text.toString()
            val i2 = findViewById<EditText>(R.id.etItem2)?.text.toString()
            val i3 = findViewById<EditText>(R.id.etItem3)?.text.toString()
            if (i1.split(" ").size >= 3 && i2.split(" ").size >= 3 && i3.split(" ").size >= 3) {
                db.saveEntry(i1, i2, i3, "😊")
                Toast.makeText(this, "Garden bloomed! Apps unlocked for today 🌸", Toast.LENGTH_LONG).show()
                finish()
            } else {
                Toast.makeText(this, "Please write at least 3 words for each item.", Toast.LENGTH_SHORT).show()
            }
        }
    }
}
